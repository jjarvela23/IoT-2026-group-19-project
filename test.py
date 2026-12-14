
import requests

url = "http://127.0.0.1:5000/api/sensors"

payload = {
    "device_id": "pico_001",
    "temperature": 24.5,
    "humidity": 65.2,
    "pressure": 100.5,
}

response = requests.post(url, json=payload)

print("Status code:", response.status_code)
print("Response:", response.json())
