# 📝 Task Management API

A RESTful API built with **FastAPI** and **SQLAlchemy** that allows users to register, authenticate, and manage their personal tasks. Each user can only access and modify their own tasks.

---

## 🚀 Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database ORM | SQLAlchemy |
| Database | PostgreSQL / SQLite |
| Migrations | Alembic |
| Authentication | JWT (PyJWT) |
| Password Hashing | pwdlib |
| Validation | Pydantic v2 |
| Config Management | pydantic-settings |

---

## 📁 Project Structure

```
├── main.py                  # App entry point
├── alembic.ini              # Alembic migration config
├── requirements.txt
├── .env                     # Environment variables (not committed)
└── src/
    ├── tasks/
    │   ├── controller.py    # Business logic
    │   ├── dtos.py          # Request/Response schemas
    │   ├── models.py        # DB model
    │   └── router.py        # Route definitions
    ├── user/
    │   ├── controller.py    # Auth logic
    │   ├── dtos.py
    │   ├── models.py
    │   └── router.py
    └── utils/
        ├── db.py            # DB session setup
        ├── helpers.py       # Auth middleware
        └── settings.py      # Env config
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/task-management-api.git
cd task-management-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
DB_CONNECTION=postgresql://user:password@localhost:5432/taskdb
SECRET_KEY=your_super_secret_key
ALGORITHM=HS256
EXP_TIME=60
```

| Variable | Description |
|---|---|
| `DB_CONNECTION` | Full SQLAlchemy database URL |
| `SECRET_KEY` | Secret used to sign JWT tokens |
| `ALGORITHM` | JWT signing algorithm (e.g. `HS256`) |
| `EXP_TIME` | Token expiry time in minutes |

### 5. Run the server

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`  
Interactive docs at `http://localhost:8000/docs`

---

## 📡 API Endpoints

### 🔐 Authentication — `/user`

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| POST | `/user/register` | Register a new user | ❌ |
| POST | `/user/login` | Login and receive JWT token | ❌ |
| GET | `/user/is_auth` | Verify token and get current user | ✅ |

#### Register — `POST /user/register`

```json
// Request Body
{
  "name": "John Doe",
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword"
}

// Response 201
{
  "id": 1,
  "name": "John Doe",
  "username": "johndoe",
  "email": "john@example.com"
}
```

#### Login — `POST /user/login`

```json
// Request Body
{
  "username": "johndoe",
  "password": "securepassword"
}

// Response 200
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

### ✅ Tasks — `/tasks`

> All task endpoints require a valid JWT token in the `Authorization` header.

**Header format:**
```
Authorization: Bearer <your_token>
```

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks/create` | Create a new task |
| GET | `/tasks/all_tasks` | Get all tasks for current user |
| GET | `/tasks/get_task/{task_id}` | Get a single task by ID |
| PUT | `/tasks/update_task/{task_id}` | Update a task |
| DELETE | `/tasks/delete_task/{task_id}` | Delete a task |

#### Create Task — `POST /tasks/create`

```json
// Request Body
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "is_completed": false
}

// Response 201
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "is_completed": false,
  "user_id": 1
}
```

---

## 🔒 Authentication Flow

```
1. Register  →  POST /user/register
2. Login     →  POST /user/login  →  receive JWT token
3. Use token →  Add "Authorization: Bearer <token>" header to all /tasks requests
```

---

## 🗄️ Database Models

### UserModel (`user_table`)

| Column | Type | Notes |
|---|---|---|
| id | Integer | Primary Key |
| name | String | |
| username | String | Unique, not null |
| email | String | |
| hash_password | String | Bcrypt hashed |

### TaskModel (`user_tasks`)

| Column | Type | Notes |
|---|---|---|
| id | Integer | Primary Key |
| title | String | |
| description | String | |
| is_completed | Boolean | Default: false |
| user_id | Integer | FK → user_table.id (CASCADE) |

---

## 🛡️ Security

- Passwords are hashed using `pwdlib` before storage — plain text is never saved
- JWT tokens are signed with a secret key and expire after a configurable duration
- All task operations verify that the requesting user owns the task
- Environment variables keep secrets out of source code

---

## 👤 Author

**Your Name**  
[GitHub](https://github.com/your-username) · [LinkedIn](https://linkedin.com/in/your-profile)

---

## 📄 License

This project is licensed under the MIT License.