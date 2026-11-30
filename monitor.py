import requests
import time

url = "https://go-whatsapp-ivv8.onrender.com/status"

while True:

    try:
        response = requests.get(url, timeout=30)

        if response.status_code == 200:
            data = response.json()
            print(data["status"], flush=True)

        else:
            print("Server error:", response.status_code)

    except requests.exceptions.RequestException as e:
        print("Connection error:", e)

    time.sleep(15 * 60)
