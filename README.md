# FastAPI Task Management API

A simple Task Management REST API built using FastAPI, MySQL, SQLAlchemy, JWT Authentication, and Alembic migrations.

---

## Features

- User Registration
- User Login with JWT Authentication
- Password Hashing using bcrypt
- Protected Routes
- Create Task
- Get User Tasks
- Update Task
- Delete Task
- MySQL Database Integration
- Alembic Database Migrations
- Pydantic Validation

---

## Technologies Used

- FastAPI
- SQLAlchemy
- MySQL
- Alembic
- Pydantic
- JWT Authentication
- Passlib (bcrypt)

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register User |
| POST | `/auth/login` | Login User |
| GET | `/auth/profile` | Get Current User Profile |

---

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks/` | Create Task |
| GET | `/tasks/` | Get All Tasks |
| PUT | `/tasks/{task_id}` | Update Task |
| DELETE | `/tasks/{task_id}` | Delete Task |

---

## Setup

### Install Requirements

```bash
pip install -r requirements.txt
```

### Create `.env`

```env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/task_management_db

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

### Run Alembic Migration

```bash
alembic upgrade head
```

### Run Server

```bash
uvicorn app.main:app --reload
```

---

## Swagger Documentation

```txt
http://127.0.0.1:8000/docs
```

---

## Project Structure

```txt
app/
│
├── core/
├── db/
├── models/
├── routers/
├── schemas/
└── main.py
```
