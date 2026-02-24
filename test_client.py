import requests
import time

BASE_URL = "http://127.0.0.1:5000"

client_data = {
    "client_id": "client_123",
    "username": "john_doe",
    "password": "mypassword"
}

# -----------------------
# Register User
# -----------------------

print("Registering user...")
response = requests.post(f"{BASE_URL}/register", json=client_data)
print(response.json())
time.sleep(5)

# -----------------------
# Authenticate User
# -----------------------

print("\nAuthenticating user...")
response = requests.post(f"{BASE_URL}/authenticate", json=client_data)
print(response.json())
time.sleep(5)

# -----------------------
# Delete User
# -----------------------

print("\nDeleting user...")
delete_payload = {
    "client_id": "client_123",
    "username": "john_doe"
}

response = requests.delete(f"{BASE_URL}/delete", json=delete_payload)
print(response.json())
time.sleep(5)

# -----------------------
# Authenticate Again (Should Fail)
# -----------------------

print("\nAuthenticating after deletion...")
response = requests.post(f"{BASE_URL}/authenticate", json=client_data)
print(response.json())
