#  FastAPI JWT Authentication System (MySQL)

A secure authentication and authorization system built using **FastAPI**, **JWT**, **MySQL**, and **SQLAlchemy** with **Role-Based Access Control (RBAC)**.

---

##  Features

✔ User Registration  
✔ User Login with JWT Token  
✔ Password Hashing using bcrypt  
✔ Protected Routes  
✔ Role-Based Access Control (Admin, User, Owner)  
✔ MySQL Database Integration  
✔ Clean Industry-Level Project Structure  

---

##  Tech Stack

- **Backend:** FastAPI  
- **Database:** MySQL  
- **ORM:** SQLAlchemy  
- **Authentication:** JWT (python-jose)  
- **Password Hashing:** bcrypt (passlib)  

---

##  Project Structure
auth_project/
│
├── app/
│ ├── main.py # Routes & FastAPI app
│ ├── database.py # MySQL connection
│ ├── models.py # Database tables
│ ├── schemas.py # Pydantic schemas
│ ├── auth.py # JWT & password hashing logic
│ ├── dependencies.py # Token & role validation
│
├── requirements.txt
└── README.md
```bash
pip install -r requirements.txt

#  run in sql:
CREATE DATABASE auth_db;
USE auth_db;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255),
    role VARCHAR(50) DEFAULT 'user'
);
#  Configure Database Connection
  #   Open app/database.py
       DATABASE_URL = "mysql+pymysql://root:root@localhost/auth_db"


# Run the Server
  uvicorn app.main:app --reload

# open
 http://127.0.0.1:8000/docs