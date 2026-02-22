# Real-Time Chat Backend (Django + WebSocket + JWT)

This project is a backend-only real-time chat system built using Django, Django REST Framework, Django Channels, and JWT authentication.

The system allows authenticated users to communicate in real time using WebSockets, supports multiple chat rooms, and stores chat history in a database.

---

## 🚀 Features

- User Registration & Login
- JWT-based Authentication
- Secure password handling
- Real-time messaging using WebSockets
- Multiple chat rooms (room-based isolation)
- Message persistence (database storage)
- Chat history API (room-wise)

---

## 🧱 Tech Stack

- Django
- Django REST Framework
- Django Simple JWT
- Django Channels
- Daphne (ASGI Server)
- SQLite (Development)
- Redis (Production ready)

---

## 📦 Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone <your-github-repo-url>
cd realtime_chat
```
### 2️⃣ Create Virtual Environment
```bash
python -m venv env
source env\Scripts\activate
```
### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
### 4️⃣ Run Migrations
```bash
python manage.py migrate
```
### 5️⃣ Start ASGI Server (IMPORTANT)
```bash
daphne realtime_chat.asgi:application
or
python -m daphne realtime_chat.asgi:application
```

## Server will run at:
```bash
http://127.0.0.1:8000
```

# 📚 API Documentation
## Base URL
```bash
http://127.0.0.1:8000/api/
```
## 🔐 Authentication APIs
### Register User
```bash
POST /api/register/
{
  "username": "testuser",
  "password": "password123"
}

Response : 
{
  "message": "User registered"
}
```

### Login User
```bash
POST /api/login/
{
  "username": "testuser",
  "password": "password123"
}

Response:
{
  "access": "<ACCESS_TOKEN>",
  "refresh": "<REFRESH_TOKEN>"
}
```
Notes :</br>
1. Access tokens expire after 1 hour (configurable in settings.py).

2. Refresh tokens can be used to generate new access tokens if needed (standard JWT flow).



## 🔌 WebSocket Connection
### Connect to Chat Room
```bash 
ws://127.0.0.1:8000/ws/chat/?token=ACCESS_TOKEN&room=global
```

Query Parameters:</br>
1. token – JWT access token from login</br>
2. room – Name of chat room (default: global)</br>


```bash 
Send Message
{
  "message": "Hello World"
}
Response: (Real-Time)
{
  "type": "chat_message",
  "username": "testuser",
  "message": "Hello World"
}
```

Notes:</br>
1. Only authenticated users with a valid token can connect.</br>
2. Messages are broadcast only to users in the same room.</br>
3. Multiple rooms are supported by changing the room query parameter.</br>


## 🧪 Multi-Room Testing

Open two WebSocket connections with different room names:

room=global </br>
room=room2

Messages sent in one room are not visible in other rooms.

## 📜 Chat History API
```bash 
GET /api/chat/history/?room=global
```
```bash
Authorization: Bearer ACCESS_TOKEN
```
```bash
Response:

[
  {
    "username": "testuser",
    "content": "Hello World",
    "room": "global",
    "timestamp": "2026-02-22T16:18:10Z"
  }
]
```
## 🧠 Architecture Overview

REST APIs handle authentication and history

WebSockets handle real-time communication

JWT tokens authenticate WebSocket connections

Django Channels groups isolate chat rooms

Messages are stored in the database

## ✅ Status

✔ Authentication </br>
✔ Real-time chat </br>
✔ Multi-room support </br>
✔ Persistent message storage </br>
✔ Production-ready architecture </br>

## 👤 Author

Developed by: <b>Md. Almas Forhadi </b> </br>
Role: Python / Django Backend Developer

---

