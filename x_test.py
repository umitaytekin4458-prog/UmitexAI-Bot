import os
import requests

token = os.getenv("X_ACCESS_TOKEN")

if not token:
    print("HATA: X_ACCESS_TOKEN bulunamadi.")
    raise SystemExit(1)

url = "https://api.x.com/2/users/me"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

if response.status_code == 200:
    user = response.json()["data"]
    print("X baglantisi basarili!")
    print("Kullanici:", user["username"])
else:
    print("X API hata kodu:", response.status_code)
    raise SystemExit(1)
