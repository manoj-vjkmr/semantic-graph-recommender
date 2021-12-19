from models import User, get_page_items, get_pagination, get_movies
from flask import Flask, request, session, redirect, url_for, render_template, flash

app = Flask(__name__)
app.secret_key = "super secret key"

@app.route("/")
def main():
    page, per_page, offset = get_page_items()
    movies, total = get_movies(offset, per_page)
    pagination = get_pagination(page=page,
                                per_page=per_page,  
                                total=total,  
                                format_total=True,  
                                format_number=True,  
                                record_name="movies",  
                                )
    return render_template("index.html",
                           movies=movies,
                           page=page,
                           total=total,
                           per_page=per_page,
                           pagination=pagination
                           )

@app.route("/showSignUp", methods=["GET","POST"])
def showSignUp():
    if request.method == "POST":
        username = request.form["inputName"]
        password = request.form["inputPassword"]

        if len(username) < 1:
            flash("Please type in a login")
        elif len(password) < 5:
            flash("Password must have at least 5 characters")
        elif not User(username).register(password):
            flash("A user with that username already exists.")
        else:
            session["username"] = username
            flash("Logged in.")
            return redirect(url_for("main"))
    return render_template("register.html")

@app.route("/showSignIn", methods=["GET", "POST"])
def showSignIn():
    if request.method == "POST":
        username = request.form["inputName"]
        password = request.form["inputPassword"]
        if not User(username).verify_password(password):
            flash("Invalid username or password.")
        else:
            session["username"] = username
            flash("Logged in.")
            return redirect(url_for("main"))
    return render_template("login.html")

@app.route("/engine")
def recommenderEngine():
    username=session.get("username")
    movies = User(username).get_recommendation()
    return render_template("recommendedMovies.html", username=username, movies=movies)

@app.route("/logout")
def logout():
    session.pop("username", None)
    flash("Logged out.")
    return redirect(url_for("main"))

@app.route("/like_movie/<movieId>")
def like_movie(movieId):
    username = session.get("username")
    if not username:
        flash("You must be logged in to like a movie.")
        return redirect(url_for("login"))
    User(username).like_movie(movieId)
    flash("Liked movie.")
    return redirect(request.referrer)

@app.route("/profile/<username>")
def profile(username):
    logged_in_username = session.get("username")
    user_being_viewed_username = username
    user_being_viewed = User(user_being_viewed_username)
    movies = user_being_viewed.get_recommanded_movies()
    return render_template(
        "profile.html",
        username=username,
        posts=movies
    )

if __name__ == "__main__":
    app.run()
