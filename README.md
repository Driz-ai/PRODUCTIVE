# Productivity App - Flask Backend API

## Project Description

Productivity App is a secure RESTful Flask API backend that allows users to create and manage their personal productivity records.

The application provides:

* User registration and authentication using Flask sessions
* Secure password hashing using Flask-Bcrypt
* User-owned resources (Posts)
* Full CRUD operations for posts
* Pagination for post listings
* Protected routes to ensure users can only access their own data

Each user can only view, create, update, or delete their own posts. Users cannot access another user's information or resources.

---

## Technologies Used

* Python 3.8.13
* Flask 2.2.2
* Flask-SQLAlchemy
* Flask-Migrate
* Flask-RESTful
* Flask-Bcrypt
* Marshmallow
* SQLite Database
* Pipenv

---

# Installation Instructions

## 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd productivity-app
```

---

## 2. Set Python Version

This project uses Python 3.8.13.

```bash
pyenv local 3.8.13
```

---

## 3. Install Dependencies

Install packages using Pipenv:

```bash
pipenv install
```

Activate the virtual environment:

```bash
pipenv shell
```

---

# Database Setup

Initialize migrations:

```bash
flask db init
```

Create a migration:

```bash
flask db migrate -m "Initial migration"
```

Apply migrations:

```bash
flask db upgrade
```

Seed the database with sample users, posts, and comments:

```bash
python -m server.seed
```

---

# Running the Application

Set the Flask application:

```bash
export FLASK_APP=server.app
```

Run the server:

```bash
flask run
```

The API will run at:

```
http://127.0.0.1:5000
```

---

# API Endpoints

## Authentication Routes

### Register User

**POST**

```
/signup
```

Creates a new user account.

Request body:

```json
{
    "username": "example",
    "password": "password123"
}
```

Response:

```json
{
    "id": 1,
    "username": "example"
}
```

---

### Login User

**POST**

```
/login
```

Authenticates a user and creates a session.

Request body:

```json
{
    "username": "example",
    "password": "password123"
}
```

---

### Check Current Session

**GET**

```
/check_session
```

Returns the currently logged-in user.

---

### Logout User

**DELETE**

```
/logout
```

Removes the user's session.

---

# Post Resource Routes

Posts are owned by users. Users can only access their own posts.

---

## Get Posts (Paginated)

**GET**

```
/posts?page=1
```

Returns the logged-in user's posts.

Example response:

```json
{
    "posts": [
        {
            "id": 1,
            "title": "Workout",
            "content": "Completed morning workout"
        }
    ],
    "page": 1,
    "pages": 1,
    "total": 1
}
```

---

## Create Post

**POST**

```
/posts
```

Request body:

```json
{
    "title": "Daily Goals",
    "content": "Complete Flask project"
}
```

---

## Update Post

**PATCH**

```
/posts/<id>
```

Request body:

```json
{
    "title": "Updated Title",
    "content": "Updated content"
}
```

---

## Delete Post

**DELETE**

```
/posts/<id>
```

Deletes a post belonging to the logged-in user.

---

# Database Models

## User

Fields:

* id
* username
* password_hash
* created_at

Relationships:

* One user has many posts
* One user has many comments

---

## Post

Fields:

* id
* title
* content
* user_id

Relationships:

* Belongs to one user

---

## Comment

Fields:

* id
* content
* user_id
* post_id

Relationships:

* Belongs to a user
* Belongs to a post

---

# Security Features

* Passwords are hashed using Flask-Bcrypt
* User sessions are used for authentication
* Protected routes require authentication
* Users can only modify their own posts
* Database relationships prevent unauthorized access

---

# Project Structure

```
productivity-app/

├── server/
│   ├── app.py
│   ├── config.py
│   ├── models.py
│   └── seed.py
│
├── resources/
│   ├── auth.py
│   └── posts.py
│
├── migrations/
│
├── Pipfile
├── Pipfile.lock
├── README.md
└── .gitignore
```

---

# Git Workflow

After completing changes:

```bash
git add .
git commit -m "Complete productivity Flask API backend"
git push origin main
```
