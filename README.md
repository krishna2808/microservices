# Microservices Django Project (Local Setup)

This repository contains **3 Django microservices**:

1. **Auth Service (User)** – manages users
2. **Order Service** – manages orders
3. **Payment Service** – manages payments

Services communicate via **HTTP REST APIs**.
This setup is for **local development only** (no Docker).

---

## Table of Contents

1. [Requirements](#requirements)
2. [Project Structure](#project-structure)
3. [Setup Instructions](#setup-instructions)
4. [Run Development Servers](#run-development-servers)
5. [Migrate Databases](#migrate-databases)
6. [Testing APIs](#testing-apis)
7. [Notes](#notes)

---

## Requirements

* Python ≥ 3.11
* Pip
* Virtualenv (recommended)
* Postman / HTTP client for testing

---

## Project Structure

```
microservices/
│
├── auth_service/
│   ├── manage.py
│   ├── auth_service/
│   └── users/
├── order_service/
│   ├── manage.py
│   ├── order_service/
│   └── orders/
└── payment_service/
    ├── manage.py
    ├── payment_service/
    └── payments/
```

---

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/krishna2808/microservices.git
cd microservices
```

2. Create virtual environments and install requirements for each service:

### Auth Service

```bash
cd auth_service
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
pip install -r requirements.txt
deactivate
cd ..
```

### Order Service

```bash
cd order_service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
deactivate
cd ..
```

### Payment Service

```bash
cd payment_service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
deactivate
cd ..
```

---

## Run Development Servers

### 1️⃣ Auth Service

```bash
cd auth_service
source venv/bin/activate
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 8001
```

### 2️⃣ Order Service

```bash
cd order_service
source venv/bin/activate
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 8002
```

### 3️⃣ Payment Service

```bash
cd payment_service
source venv/bin/activate
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 8003
```

> Services communicate via HTTP:
>
> * Auth: `http://localhost:8001`
> * Order: `http://localhost:8002`
> * Payment: `http://localhost:8003`

---

## Migrate Databases (Per Service)

Each service has its own database (SQLite by default for local setup):

```bash
# Auth Service
cd auth_service
source venv/bin/activate
python manage.py makemigrations
python manage.py migrate

# Order Service
cd order_service
source venv/bin/activate
python manage.py makemigrations
python manage.py migrate

# Payment Service
cd payment_service
source venv/bin/activate
python manage.py makemigrations
python manage.py migrate
```

---

## Testing APIs

### 1️⃣ Auth Service – Validate User

```http
POST http://localhost:8001/api/validate/
Content-Type: application/json

{
  "user_id": 1
}
```

Response:

```json
{
  "valid": true,
  "user": {"id": 1, "name": "Krishna"}
}
```

---

### 2️⃣ Order Service – Create Order

```http
POST http://localhost:8002/api/create/
Content-Type: application/json

{
  "user_id": 1
}
```

Response:

```json
{
  "message": "Order created successfully",
  "user": {"id": 1, "name": "Krishna"}
}
```

---

### 3️⃣ Payment Service – Process Payment

```http
POST http://localhost:8003/api/pay/
Content-Type: application/json

{
  "order_id": 1,
  "amount": 500
}
```

Response:

```json
{
  "message": "Payment successful",
  "order_id": 1,
  "amount": 500
}
```

---

## Notes

* Each service has its **own database** (SQLite for local)
* Microservices communicate via **HTTP REST API only**
* No ForeignKey across services; only **IDs**
* You can test using Postman, cURL, or browser

---

### Shortcut Commands

```bash
# Auth service
cd auth_service
source venv/bin/activate
python manage.py runserver 8001

# Order service
cd order_service
source venv/bin/activate
python manage.py runserver 8002

# Payment service
cd payment_service
source venv/bin/activate
python manage.py runserver 8003
```

---


