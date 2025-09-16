import requests

url = "https://example.com/api/signup"
payload = {
    "username": "patrick123",
    "email": "patrick@example.com",
    "password": "securePassword!"
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())