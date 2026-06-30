import os
import json
import base64
import hashlib
from datetime import datetime

from cryptography.fernet import Fernet

LICENSE_FILE = "license.dat"

# =====================================================
# APPLICATION SECRET
# =====================================================

_APP_SECRET = "TubeFactoryPro_v1_2026"

FERNET_KEY = base64.urlsafe_b64encode(
    hashlib.sha256(
        _APP_SECRET.encode("utf-8")
    ).digest()
)

cipher = Fernet(FERNET_KEY)


# =====================================================
# SAVE
# =====================================================

def save_license(license_key, hwid):

    data = {

        "license_key": license_key,

        "hwid": hwid,

        "status": "active",

        "activated_at":
            datetime.utcnow().isoformat()

    }

    raw = json.dumps(
        data,
        ensure_ascii=False
    ).encode("utf-8")

    encrypted = cipher.encrypt(raw)

    with open(LICENSE_FILE, "wb") as f:

        f.write(encrypted)


# =====================================================
# LOAD
# =====================================================

def load_license():

    if not os.path.exists(LICENSE_FILE):
        return None

    try:

        with open(
            LICENSE_FILE,
            "rb"
        ) as f:

            encrypted = f.read()

        raw = cipher.decrypt(
            encrypted
        )

        data = json.loads(
            raw.decode("utf-8")
        )

        if not isinstance(data, dict):
            return None

        if "license_key" not in data:
            return None

        if "hwid" not in data:
            return None

        return data

    except Exception:

        return None


# =====================================================
# HAS LICENSE
# =====================================================

def has_license():

    return load_license() is not None


# =====================================================
# REMOVE
# =====================================================

def remove_license():

    try:

        if os.path.exists(LICENSE_FILE):

            os.remove(LICENSE_FILE)

    except Exception:

        pass