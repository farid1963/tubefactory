import uuid
import hashlib


def get_hwid():
    """
    Generate Hardware ID unik berdasarkan MAC Address.
    """

    mac = str(uuid.getnode())

    hwid = hashlib.sha256(
        mac.encode()
    ).hexdigest().upper()

    return hwid