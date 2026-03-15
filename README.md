# FastAPI Basics

A beginner-friendly project covering the core concepts of **FastAPI** — a modern, high-performance Python web framework for building REST APIs.

## Topics Covered

- Setting up a FastAPI application
- Defining routes with `@app.get`, `@app.post`, `@app.put`, `@app.delete`
- Request & response validation using **Pydantic** models
- Async route handlers (`async def`)
- Application lifespan events (startup / shutdown) with `@asynccontextmanager`
- Dependency injection with `Depends`
- Connecting to a **PostgreSQL** database using **SQLAlchemy** (async)
- Defining ORM models with `declarative_base`
- Performing async CRUD operations with `AsyncSession`
- Database seeding on startup
- Auto-generated interactive API docs via `/docs` (Swagger UI)

## Project Structure

```
├── main.py              # FastAPI app, route handlers, lifespan
├── models.py            # Pydantic schemas for request/response validation
├── database.py          # Async SQLAlchemy engine & session factory
├── database_models.py   # SQLAlchemy ORM models (mapped to DB tables)
└── requirements.txt     # Project dependencies
```

## API Endpoints

| Method   | Endpoint          | Description                  |
|----------|-------------------|------------------------------|
| `GET`    | `/`               | Health check                 |
| `GET`    | `/products`       | Retrieve all products        |
| `GET`    | `/products/{id}`  | Retrieve a product by ID     |
| `POST`   | `/products`       | Create a new product         |
| `PUT`    | `/products`       | Update an existing product   |
| `DELETE` | `/products`       | Delete a product by ID       |

## Prerequisites

- Python 3.10+
- PostgreSQL running locally

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure the database**  
   Update the connection URL in [database.py](database.py):
   ```python
   db_url = "postgresql+asyncpg://<user>:<password>@localhost:5432/<db_name>"
   ```

3. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```

4. **Explore the API**  
   Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive Swagger UI.

## Tech Stack

| Tool | Purpose |
|---|---|
| [FastAPI](https://fastapi.tiangolo.com/) | Web framework |
| [Pydantic v2](https://docs.pydantic.dev/) | Data validation |
| [SQLAlchemy 2.0](https://docs.sqlalchemy.org/) | ORM & async DB access |
| [asyncpg](https://github.com/MagicStack/asyncpg) | Async PostgreSQL driver |
| [Uvicorn](https://www.uvicorn.org/) | ASGI server |
