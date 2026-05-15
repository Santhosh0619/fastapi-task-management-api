# FastAPI Task Management API

A Task Management REST API built using FastAPI, MySQL, SQLAlchemy, JWT Authentication, Role Based Access Control (RBAC), and Alembic migrations.

---

## Features

- User Registration
- User Login with JWT Authentication
- Password Hashing using bcrypt
- Protected Routes
- Role Based Access Control (Admin & User)
- Admin can Create Tasks
- Admin can Update Tasks
- Admin can Delete Tasks
- Admin can View All Tasks
- Users can View Only Assigned Tasks
- Task Assignment System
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
| GET | `/auth/users` | Get All Users (Admin Only) |

---

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks/` | Create Task (Admin Only) |
| GET | `/tasks/` | Get Assigned Tasks (User) |
| GET | `/tasks/admin` | Get All Tasks (Admin Only) |
| PUT | `/tasks/{task_id}` | Update Task (Admin Only) |
| DELETE | `/tasks/{task_id}` | Delete Task (Admin Only) |

---

## Database Design

### Users Table

| Column | Type |
|---|---|
| id | Integer |
| name | String |
| email | String |
| password | String |
| role | String |

---

### Tasks Table

| Column | Type |
|---|---|
| id | Integer |
| title | String |
| description | String |
| assigned_to_id | Integer (Foreign Key) |
| assigned_by_id | Integer (Foreign Key) |
| created_at | DateTime |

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