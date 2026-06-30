import requests
from packaging.version import Version

APP_VERSION = "1.0.0"

VERSION_URL = (
    "https://nrkgakujpkcizhdoxkgn.supabase.co/functions/v1/version"
)


class VersionChecker:

    def check(self):

        try:

            response = requests.get(
                VERSION_URL,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            if not data.get("success"):
                return None

            version = data.get("version", {})

            latest = version.get(
                "latest",
                APP_VERSION
            )

            return {

                "update_available":
                    Version(latest) > Version(APP_VERSION),

                "current": APP_VERSION,

                "latest": latest,

                "force_update":
                    version.get("force_update", False),

                "download_url":
                    version.get("download_url", ""),

                "changelog":
                    version.get("changelog", [])

            }

        except Exception:

            return None