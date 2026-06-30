import requests
from version import APP_VERSION

API = "https://YOURDOMAIN/api/releases/latest?product=PRODUCT_ID"

def check_update():
    try:
        r = requests.get(API, timeout=5)

        if r.status_code != 200:
            return None

        data = r.json()

        latest = data["version"]

        if latest != APP_VERSION:
            return data

        return None

    except Exception:
        return None