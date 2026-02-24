# Authentication Microservice

## Overview

The **Authentication Microservice** provides user registration, authentication verification, and user removal functionality for multiple client applications.

This service allows different client applications (identified by `client_id`) to securely:

- Register new users
- Authenticate existing users
- Delete users

Each client is isolated from other clients. A client can only manage (authenticate or delete) users that were registered under its own `client_id`.

Passwords are securely stored as **SHA-256 hashed values**, never in plain text.

---

# Communication Contract (DO NOT CHANGE)

This microservice communicates using:

- **Protocol:** HTTP
- **Architecture Style:** REST
- **Data Format:** JSON (Request and Response)
- **Port:** 5000
- **Base URL:**  http://localhost:5000

All requests must include Content-Type: application/json.

---


---

# Endpoint Summary

| Method | Endpoint | Purpose |
|--------|----------|----------|
| POST   | `/register`     | Register a new user |
| POST   | `/authenticate` | Verify user credentials |
| DELETE | `/delete`       | Remove an existing user |

---

# 1. User Registration

## Description
Registers a new user for a specific client application.

- A username must be unique **per client**
- Passwords are hashed before storage
- Duplicate usernames for the same client are rejected

---

## How to PROGRAMMATICALLY REQUEST Data
### Endpoint 
    POST /register

### Required JSON Parameters
| Parameter | Type   | Required | Description                                    |
|-----------|--------|----------|------------------------------------------------|
| client_id | string | Yes      | Unique identifier for client application       |
| username  | string | Yes      | Username to register                           |
| password  | string | Yes      | Plain-text password (will be hashed by server) |

---

### Example Request (Python)
```python
import requests

url = "http://localhost:5000/register"

payload = {
    "client_id": "client_123",
    "username": "john_doe",
    "password": "mypassword"
}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())
```

## How to PROGRAMMATICALLY RECEIVE Data
Success Response (201)
{
  "success": true
}
Error Response – Username Already Exists (409)
{
  "success": false,
  "error_message": "Username already exists"
}
Error Response – Invalid Input (400)
{
  "success": false,
  "error_message": "Invalid input"
}

---


# 2. User Authentication

## Description
Verifies whether a user is authorized for a specific client application.

    - User must exist under the requesting client_id
    - Password must match stored hash
    - No user data is modified during authentication
    - Response time is under 1 second

## How to PROGRAMMATICALLY REQUEST Data
### Endpoint
POST /authenticate

### Required JSON Parameters
| Parameter | Type   | Required | Description                                    |
|-----------|--------|----------|------------------------------------------------|
| client_id | string | Yes      | Unique identifier for client application       |
| username  | string | Yes      | Username to register                           |
| password  | string | Yes      | Plain-text password (will be hashed by server) |

### Example Request (Python)
```python
import requests
url = "http://localhost:5000/authenticate"

payload = {
    "client_id": "client_123",
    "username": "john_doe",
    "password": "mypassword"
}

response = requests.post(url, json=payload)
print(response.json())
How to PROGRAMMATICALLY RECEIVE Data
Successful Authentication (200)
{
  "authorized": true
}
Failed Authentication (401)
{
  "authorized": false,
  "error_message": "User not found or incorrect password"
}
Invalid Input (400)
{
  "authorized": false,
  "error_message": "Invalid input"
}
```

# 3. User Removal

## Description
Deletes a user from the authentication system.
    - Only the client that registered the user may delete the user
    - Deletion attempts are logged in deletion.log
    - Both successful and failed attempts are logged

## How to PROGRAMMATICALLY REQUEST Data
### Endpoint
    DELETE /delete

### Required JSON Parameters
| Parameter | Type   | Required | Description                                    |
|-----------|--------|----------|------------------------------------------------|
| client_id | string | Yes      | Unique identifier for client application       |
| username  | string | Yes      | Username to register                           |
| password  | string | Yes      | Plain-text password (will be hashed by server) |

### Example Request (Python)
```python
import requests

url = "http://localhost:5000/delete"
payload = {
    "client_id": "client_123",
    "username": "john_doe"
}

response = requests.delete(url, json=payload)
print(response.json())
How to PROGRAMMATICALLY RECEIVE Data
Successful Deletion (200)
{
  "success": true
}
User Does Not Exist (404)
{
  "success": false,
  "error_message": "User does not exist"
}
Invalid Input (400)
{
  "success": false,
  "error_message": "Invalid input"
}
```


# UML Sequence Diagram

Below is a UML sequence diagram showing the authentication process.

![Sprint Backlog Screenshot](UML.png)