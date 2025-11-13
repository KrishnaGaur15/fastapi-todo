# API Documentation – ToDo Project (FastAPI)

##  Base URL

```http://127.0.0.1:8000```

-------------------------------------------------------------------------------------------------

##  Authentication
> No authentication required (for assignment purposes).  
> Anyone can access all endpoints directly.  

-------------------------------------------------------------------------------------------------

##  API Endpoints

### 1. Create a Task
**`POST /api/tasks`**

####  Request Body (JSON)
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "due_date": "2025-11-15",
  "status": "pending"
}
```

####  Response (JSON)
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "due_date": "2025-11-15",
  "status": "pending",
  "message": "Task created successfully"
}
```

####  Notes
- `title` is required.  
- `due_date` format: `YYYY-MM-DD`.

-------------------------------------------------------------------------------------------------

### 2. List All Tasks
**`GET /api/tasks`**

####  Response (JSON)
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "due_date": "2025-11-15",
    "status": "pending"
  },
  {
    "id": 2,
    "title": "Call plumber",
    "description": "Fix kitchen sink",
    "due_date": "2025-11-20",
    "status": "completed"
  }
]
```

####  Notes
- Returns all tasks in the database.  
- Automatically sorts by task ID (ascending).

-------------------------------------------------------------------------------------------------

### 3. Get a Single Task by ID
**`GET /api/tasks/{task_id}`**

####  Example
`GET /api/tasks/1`

####  Response (JSON)
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "due_date": "2025-11-15",
  "status": "pending"
}
```

####  Error Example
```json
{
  "detail": "Task not found"
}
```

-------------------------------------------------------------------------------------------------

### 4. Update a Task
**`PUT /api/tasks/{task_id}`**

####  Request Body (JSON)
```json
{
  "title": "Buy groceries and fruits",
  "description": "Milk, eggs, bread, apples",
  "due_date": "2025-11-18",
  "status": "completed"
}
```

####  Response (JSON)
```json
{
  "message": "Task updated successfully",
  "task": {
    "id": 1,
    "title": "Buy groceries and fruits",
    "description": "Milk, eggs, bread, apples",
    "due_date": "2025-11-18",
    "status": "completed"
  }
}
```

-------------------------------------------------------------------------------------------------

### 5. Delete a Task
**`DELETE /api/tasks/{task_id}`**

####  Example
`DELETE /api/tasks/1`

####  Response (JSON)
```json
{
  "message": "Task deleted successfully"
}
```

####  Error Example
```json
{
  "detail": "Task not found"
}
```

-------------------------------------------------------------------------------------------------

##  UI Routes (HTML Templates)

These routes render Bootstrap-based web pages using Jinja2 templates:

| Method |      Endpoint       |         Description         |
|:-------|:--------------------|:----------------------------|
| `GET`  | `/`                 | View list of all tasks      |
| `GET`  | `/add`              | Display "Add New Task" form |
| `POST` | `/add`              |  Submit new task form       |
| `GET`  | `/edit/{task_id}`   |  Display "Edit Task" form   | 
| `POST` | `/edit/{task_id}`   | Submit task updates         |
| `GET`  | `/delete/{task_id}` | Delete selected task        |

-------------------------------------------------------------------------------------------------

##  Database
- **SQLite3** is used as the database engine.
- Tasks are stored in a table named `tasks` with columns:

|    Column     |                Type                   |         Description         |
|:--------------|:--------------------------------------|:----------------------------|
| `id`          | INTEGER (Primary Key, Auto Increment) | Unique task identifier      |
| `title`       | TEXT                                  | Task title                  |
| `description` | TEXT                                  | Task details                |
| `due_date`    | TEXT                                  | Date in `YYYY-MM-DD`        |
| `status`      | TEXT                                  | `"pending"` or `"completed"`|

-------------------------------------------------------------------------------------------------

##  Testing
- All endpoints tested using **pytest** + **httpx (ASGITransport)**.  
- Run tests:
  ```bash
  pytest -v
  ```
- All tests currently **passing **.

-------------------------------------------------------------------------------------------------

##  Tech Stack
|   Component   |    Library    |
|---------------|---------------|
| Web Framework | FastAPI       |
| Templates     | Jinja2        |
| Database      | SQLite        |
| Server        | Uvicorn       |
| Testing       | pytest, httpx |