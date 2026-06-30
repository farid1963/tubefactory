import requests

SUPABASE_FUNCTION = "https://nrkgakujpkcizhdoxkgn.supabase.co/functions/v1"

API_KEY = "tfp_2A8cXv91LkP7QmR6ZsN4Yw5B8HdE5FxUa"

TIMEOUT = 20


def activate(license_key, device_id, device_name, app_version):

    try:

        response = requests.post(

            f"{SUPABASE_FUNCTION}/activate-license",

            headers={
                "x-api-key": API_KEY
            },

            json={
                "license_key": license_key,
                "device_id": device_id,
                "device_name": device_name,
                "app_version": app_version
            },

            timeout=TIMEOUT

        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


def dashboard(license_key):

    try:

        response = requests.get(

            f"{SUPABASE_FUNCTION}/dashboard",

            headers={
                "x-api-key": API_KEY,
                "x-license-key": license_key
            },

            timeout=TIMEOUT

        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


def feedback(data):

    try:

        response = requests.post(

            f"{SUPABASE_FUNCTION}/feedback",

            headers={
                "x-api-key": API_KEY
            },

            json=data,

            timeout=TIMEOUT

        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


def version():

    try:

        response = requests.get(

            f"{SUPABASE_FUNCTION}/version",

            headers={
                "x-api-key": API_KEY
            },

            timeout=TIMEOUT

        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


def deactivate(license_key, device_id):

    try:

        response = requests.post(

            f"{SUPABASE_FUNCTION}/deactivate-license",

            headers={
                "x-api-key": API_KEY
            },

            json={
                "license_key": license_key,
                "device_id": device_id
            },

            timeout=TIMEOUT

        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }