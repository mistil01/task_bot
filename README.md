# Todo App Backend

REST API for task and category management built with FastAPI, PostgreSQL, and Redis caching.

## Architecture

The project follows clean architecture principles with clear separation of concerns:

```
app/
├── main.py                 # Application entry point
├── core/
│   └── config.py           # Application settings
├── db/
│   └── session.py          # Database session management
├── models/
│   ├── base.py
│   ├── task.py
│   └── category.py
├── schemas/                # Pydantic models (API contracts)
│   ├── task.py
│   └── category.py
├── repositories/           # Data access layer
│   ├── task.py
│   └── category.py
├── services/                # Business logic layer
│   ├── task.py
│   └── category.py
├── cache/
│   └── redis.py             # Redis caching backend
└── api/
    ├── dependencies.py
    └── routers/
        ├── task.py
        └── category.py
```

## Tech Stack

- **FastAPI** — modern async web framework
- **PostgreSQL** — relational database
- **SQLAlchemy** — ORM
- **Redis** — caching layer for optimized read performance
- **Docker** — containerized PostgreSQL and Redis instances

## Design Patterns

- **Repository Pattern** — isolates data access logic from business logic
- **Service Layer** — encapsulates business rules and cache management
- **Dependency Injection** — FastAPI's `Depends` used throughout for loose coupling

## Setup

### 1. Start dependencies (PostgreSQL & Redis)

```bash
docker run --name pg-container -e POSTGRES_PASSWORD=admin -d -p 15432:5432 postgres
docker run --name redis-container -d -p 6379:6379 redis
```

### 2. Install dependencies

```bash
python -m venv venv
venv\Scripts\Activate.ps1   # Windows
pip install -r requirements.txt
```

### 3. Run the server

```bash
uvicorn app.main:app --port 8080 --reload
```

API docs available at `http://127.0.0.1:8080/docs`

## API Reference

Base URL: `http://localhost:8080`

### Tasks

#### 1) Get all tasks (`GET /tasks`)

Request body: **none**

Response:
- Status: `200 OK`
- Body: JSON array of tasks

```json
[
  {
    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
    "title": "Finish homework",
    "completed": false
  },
  {
    "id": "f4d8d97d-27b2-4f74-9c14-f1f8ee9b9d4f",
    "title": "Review PR",
    "completed": true
  }
]
```

If there are no tasks:

```json
[]
```

#### 2) Create a task (`POST /tasks`)

Request body:

```json
{
  "title": "Prepare lesson"
}
```

Response:
- Status: `201 Created` (`200 OK` also acceptable)
- Body: the created task

```json
{
  "id": "b1b3d9d7-7d47-4f30-a9f6-9dce7d8f43d2",
  "title": "Prepare lesson",
  "completed": false
}
```

#### 3) Update a task (`PATCH /tasks/{id}`)

`id` path parameter: string UUID.

Request body: only the fields being changed (one or more).

Title only:

```json
{
  "title": "Prepare REST lesson"
}
```

Completed status only:

```json
{
  "completed": true
}
```

Both fields:

```json
{
  "title": "Prepare REST lesson",
  "completed": true
}
```

Response:
- Status: `200 OK`
- Body: the updated task

```json
{
  "id": "b1b3d9d7-7d47-4f30-a9f6-9dce7d8f43d2",
  "title": "Prepare REST lesson",
  "completed": true
}
```

#### 4) Delete a task (`DELETE /tasks/{id}`)

`id` path parameter: string UUID.

Request body: **none**

Response:
- Status: `204 No Content`
- Body: **none**

### Categories

#### 5) Get all categories (`GET /categories`)

Request body: **none**

Response:
- Status: `200 OK`
- Body: JSON array of categories

```json
[
  {
    "id": "fbbf0f30-c8e8-4a5f-a9c7-2cf5b29b9a0d",
    "name": "Study"
  },
  {
    "id": "eb455b06-6c8d-4d5d-8d76-4a0a857ff2e4",
    "name": "Work"
  }
]
```

If there are no categories:

```json
[]
```

#### 6) Create a category (`POST /categories`)

Request body:

```json
{
  "name": "Study"
}
```

Response:
- Status: `201 Created` (`200 OK` also acceptable)
- Body: the created category

```json
{
  "id": "fbbf0f30-c8e8-4a5f-a9c7-2cf5b29b9a0d",
  "name": "Study"
}
```

#### 7) Update a category (`PATCH /categories/{id}`)

`id` path parameter: string UUID.

Request body: only the fields being changed.

```json
{
  "name": "Household"
}
```

Response:
- Status: `200 OK`
- Body: the updated category

```json
{
  "id": "fbbf0f30-c8e8-4a5f-a9c7-2cf5b29b9a0d",
  "name": "Household"
}
```

If the category is not found:
- Status: `404 Not Found`

```json
{
  "detail": "Category not found"
}
```

#### 8) Delete a category (`DELETE /categories/{id}`)

`id` path parameter: string UUID.

Request body: **none**

Response:
- Status: `204 No Content`
- Body: **none**

If the category is not found:
- Status: `404 Not Found`

```json
{
  "detail": "Category not found"
}
```