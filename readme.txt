# Knowledge Graph Recommender System for the IMDB movie dataset

A full-stack web application that leverages a semantic network to generate personalized movie recommendations. Built with Neo4j and Flask, we ingest over 85,000 records from the IMDb dataset to construct a highly connected knowledge graph, enabling complex relational queries to recommend movies based on shared actors, directors, genres, and user interaction history.

## Quick Overview

Traditional relational databases often struggle with the complex, many-to-many relationships inherent in recommendation systems. Here, we explore the use of a **Knowledge Graph** to model real-world entities (movies, people, categories) and their interactions. By traversing this graph, the application efficiently identifies non-obvious connections to provide high-quality recommendations.

### Key Features

* **Graph DB:** Neo4j to store and query the connected movie and user data.
* **Personalized Recommendations:** Cypher queries analyze a user's "Liked" history to find similar movies based on shared attributes (directors, producers, writers, categories).
* **Interactive Web Interface:** A lightweight Flask front-end with user authentication, allowing users to browse movies, log preferences, and view recommendations.
* **Dynamic Node Creation:** New user registrations handled by creating specific `User` nodes and mapping new `Liked` relationships in real-time.

## Key tech used

* **DB:** Neo4j (Graph Database), Cypher Query Language
* **Backend:** Python, Flask
* **Frontend:** HTML5, CSS3, Bootstrap
* **Dataset:** IMDb Movies Dataset 

## Graph Data Model (Schema)

The knowledge graph consists of **6 Node Labels** and **8 Relationship Types**.

**Nodes:**

* `Movie`
* `Person`
* `Country`
* `Language`
* `Category`
* `User`

**Relationships:**

* `(Person)-[:ACTED_IN]->(Movie)`
* `(Person)-[:DIRECTED]->(Movie)`
* `(Person)-[:PRODUCED]->(Movie)`
* `(Person)-[:WROTE]->(Movie)`
* `(Movie)-[:RELEASE_COUNTRY]->(Country)`
* `(Movie)-[:AVAILABLE_LANGUAGE]->(Language)`
* `(Movie)-[:IS_CATEGORY]->(Category)`
* `(User)-[:LIKED]->(Movie)`

## Code Structure

```text
├── knowledgegraph.txt    # Core Cypher queries used to build the graph from CSVs
├── app.py                # Main Flask application (Routing, Sessions, Auth)
├── models.py             # Database connector and Cypher recommendation queries
├── static/               # CSS stylesheets and static assets
└── templates/            # HTML templates
    ├── layout.html       # Base template
    ├── index.html        # Homepage / Movie catalog
    ├── login.html        # User authentication
    ├── register.html     # User registration
    └── RecommendedMovies.html # Recommendation results view

## Results

### The Knowledge Graph


### Front-End Interface
