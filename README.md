# 🚀 Mock API Service (FastAPI)

## 📌 Overview

This project is a **production-grade mock REST API service** built using **FastAPI**.
It simulates a real backend system and supports full CRUD operations for a User entity.

The API is designed to be consumed by external applications (e.g., Spring Boot) and follows industry best practices such as:

* Async processing
* Logging
* Error handling
* Input validation

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Framework:** FastAPI
* **Server:** Uvicorn
* **Testing:** Postman
* **Tunneling:** ngrok
* **Documentation:** Swagger UI

---

## 📂 Project Structure

```
project/
│── main.py          # Main FastAPI application
│── models.py        # Pydantic models
│── requirements.txt # Dependencies
│── README.md        # Documentation
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone 
cd project
```

---


### 2 Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3 Run the server
```bash
uvicorn main:app --reload
```

---

### 4 Access API Docs (Swagger UI)

```
http://127.0.0.1:8000/docs
```

---

##  Expose API using ngrok

```bash
ngrok http 8000
```

👉 Use the generated URL:

```
https://<your-ngrok-url>/docs
```

---

## 📊 API Endpoints

| Method | Endpoint    | Description    |
| ------ | ----------- | -------------- |
| GET    | /users      | Get all users  |
| GET    | /users/{id} | Get user by ID |
| POST   | /users      | Create user    |
| PUT    | /users/{id} | Update user    |
| DELETE | /users/{id} | Delete user    |

---

## 📥 Sample Request (POST /users)

```json
{
  "name": "Alice",
  "email": "alice@example.com"
}
```

---

## 📤 Sample Response

```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com",
  "createdAt": "2026-04-13T10:00:00"
}
```

---

## ⚠️ Error Handling

All errors return structured JSON:

```json
{
  "error": "User not found",
  "status": 404
}
```

---

## 📌 Features Implemented

* ✅ CRUD operations
* ✅ Async API handling
* ✅ Simulated latency
* ✅ Logging (INFO, WARNING, ERROR)
* ✅ Input validation
* ✅ Custom error responses
* ✅ Unique email constraint

---

## 🧪 Testing

* Tested using **Postman**
* Includes:

  * Success scenarios
  * Error cases (invalid input, not found, duplicate email)

---

## 📦 Deliverables

* ✔ Source code
* ✔ README.md
* ✔ Postman collection (attached separately)
* ✔ ngrok public URL

---

## 👨‍💻 Author

Backend Developer Assignment Submission

---
