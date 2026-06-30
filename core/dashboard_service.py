import json
from pathlib import Path

import requests

from core.api import API_KEY
from core.banner_cache import BannerCache


DASHBOARD_URL = (
    "https://nrkgakujpkcizhdoxkgn.supabase.co/functions/v1/dashboard"
)

CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(exist_ok=True)

CACHE_FILE = CACHE_DIR / "dashboard.json"

TIMEOUT = 15


class DashboardService:

    def __init__(self, license_key: str):

        self.license_key = license_key

    # ==========================================
    # FETCH
    # ==========================================

    def fetch(self):

        response = requests.get(

            DASHBOARD_URL,

            headers={

                "x-api-key": API_KEY,

                "x-license-key": self.license_key

            },

            timeout=TIMEOUT

        )

        response.raise_for_status()

        data = response.json()

        if data.get("success"):

            self.save_cache(data)

            for banner in data.get(
                "banners",
                []
            ):

                BannerCache().update(
                    banner
                )

        return data

    # ==========================================
    # LOAD
    # ==========================================

    def load(self):

        try:

            return self.fetch()

        except Exception:

            return self.load_cache()

    # ==========================================
    # SAVE CACHE
    # ==========================================

    def save_cache(self, data):

        CACHE_FILE.write_text(

            json.dumps(

                data,

                indent=4,

                ensure_ascii=False

            ),

            encoding="utf-8"

        )

    # ==========================================
    # LOAD CACHE
    # ==========================================

    def load_cache(self):

        if not CACHE_FILE.exists():

            return self.default_data()

        try:

            return json.loads(

                CACHE_FILE.read_text(
                    encoding="utf-8"
                )

            )

        except Exception:

            return self.default_data()

    # ==========================================
    # DEFAULT
    # ==========================================

    @staticmethod
    def default_data():

        return {

            "success": False,

            "username": "",

            "status": "Inactive",

            "license_type": "",

            "latest_version": "",

            "current_version": "",

            "release_date": "",

            "download_url": "",

            "has_update": False,

            "banners": []

        }