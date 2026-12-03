# 🎬 Movie Management System API

A Movie Management REST API built with **FastAPI, SQLAlchemy, Pydantic, and SQLite**. This project supports creating, reading, updating, and deleting movie records with request validation.

## 🚀 Features

- Create a new movie.
- Retrieve all movies.
- Retrieve a specific movie by ID.
- Update existing movie information.
- Delete a movie by ID.
- Prevent duplicate movie IDs.
- Validate movie information using Pydantic.
- Restrict movie genres to predefined categories.
- Validate movie duration and rating.

## 🛠️ Technologies Used

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

## 📁 Project Structure

```text
Movie-Management-API/
│
├── main.py
├── models.py
├── database.py
├── movie.db
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate to the project directory**

```bash
cd Movie-Management-API
```

**3. Install dependencies**

```bash
pip install fastapi uvicorn sqlalchemy
```

**4. Run the application**

```bash
uvicorn main:app --reload
```

**5. Open Swagger UI**

Visit:

```text
http://127.0.0.1:8000/docs
```

## 📌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/movies` | Get all movies |
| GET | `/movies/{movie_id}` | Get a movie by ID |
| POST | `/create_movies` | Create a new movie |
| PUT | `/update/{movie_id}` | Update a movie |
| DELETE | `/delete/{movie_id}` | Delete a movie |

## 📝 Request Body Examples

### 1. Create Movie (POST)

Endpoint:

```text
POST /create_movies
```

Example JSON:

```json
{
    "movie_id": 1,
    "title": "Inception",
    "director": "Christopher Nolan",
    "genre": "action",
    "duration": 148,
    "rating": 4.8
}
```

### 2. Update Movie (PUT)

Endpoint:

```text
PUT /update/1
```

Example JSON:

```json
{
    "title": "Inception Updated",
    "rating": 4.9
}
```

Only the provided fields will be updated. Other movie information will remain unchanged.

### 3. Get All Movies (GET)

```text
GET /movies
```

Returns all movies stored in the database.

### 4. Get Single Movie (GET)

```text
GET /movies/1
```

Returns the movie with the specified movie ID.

### 5. Delete Movie (DELETE)

```text
DELETE /delete/1
```

Deletes the movie with the specified ID.

## ✅ Data Validation Rules

| Field | Validation |
|---|---|
| movie_id | Must be greater than 0 |
| title | Maximum 100 characters |
| director | Maximum 100 characters |
| genre | Must be action, comedy, drama, or thriller |
| duration | Must be greater than 0 |
| rating | Must be greater than 0 and less than 6 |

Invalid request body data is automatically rejected by FastAPI with a **422 Unprocessable Entity** response.

## ⚠️ Error Handling

The API handles common errors:

- **400 Bad Request:** Movie ID already exists.
- **404 Not Found:** Movie ID does not exist.
- **422 Unprocessable Entity:** Invalid request data or validation failure.

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 👨‍💻 Author

Developed as a Python backend development project using FastAPI and SQLAlchemy.
