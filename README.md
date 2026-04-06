# 💰 Finance Dashboard Backend (FastAPI)

## 📌 Overview

This project is a backend system for a finance dashboard that manages users, financial records, and provides analytical insights. It is designed with a clean architecture, role-based access control, and secure authentication.

---


---

## 📦 Dependencies
All dependencies are listed in `requirements.txt`. Install using:
pip install -r requirements.txt

---

## 🚀 Features

### 🔐 Authentication & Authorization

* JWT-based authentication
* Role-based access control (RBAC)
* Roles:

  * **Admin** → full access
  * **Analyst** → read + analytics
  * **Viewer** → read-only

---

### 👤 User Management

* Create users
* Assign roles
* Login to receive JWT token

---

### 💵 Financial Records

* Create, read, update, delete (CRUD)
* Fields:

  * Amount
  * Type (income/expense)
  * Category
  * Date
  * Notes
* Filtering support:

  * By type
  * By category

---

### 📊 Dashboard APIs

#### 1. Summary

* Total income
* Total expenses
* Net balance

#### 2. Category Breakdown

* Income & expense per category

#### 3. Recent Activity

* Last 5 transactions

#### 4. Monthly Trends

* Aggregated income/expense by month

---

## 🏗️ Project Structure

```
app/
  main.py              # Entry point
  auth.py              # JWT logic
  database.py          # In-memory storage
  schemas.py           # Pydantic models
  dependencies.py      # Shared dependencies
  routes/
      users.py
      records.py
      dashboard.py
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <repo-url>
cd finance_dashboard
```

### 2. Create virtual environment

```
python -m venv .venv
```

### 3. Activate environment

```
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Run server

```
uvicorn app.main:app --reload
```

---

## 📡 API Documentation

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 🔑 Authentication Flow

1. Create user
2. Login → receive JWT token
3. Click **Authorize** in Swagger
4. Enter:

```
Bearer <your_token>
```

5. Access protected endpoints

---

## 🧠 Design Decisions

* Used **FastAPI** for speed and automatic documentation
* Used **Pydantic** for validation
* Implemented **JWT authentication** for security
* Structured project for scalability and maintainability

---

## ⚠️ Limitations

- Uses **in-memory storage**, so data is lost on server restart
- No persistent database integration (e.g., PostgreSQL)
- No password-based authentication (login is simplified)
- JWT tokens are not refreshed (no refresh token mechanism)
- No pagination for large datasets
- No rate limiting or request throttling
- No input sanitization for edge cases (e.g., very large values)
- No audit logs or history tracking
- Filtering is limited to basic fields (type and category only)

---

## 🧠 Design Tradeoffs

- Chose in-memory storage for simplicity and rapid development
- Focused on API design and logic over persistence layer
- Implemented JWT authentication to simulate real-world systems
- Prioritized modular architecture for scalability

---

## 🚀 Future Improvements

* Database integration (PostgreSQL)
* Password hashing
* Pagination
* Rate limiting
* Deployment

---

## 👨‍💻 Author

Arpit Saha
