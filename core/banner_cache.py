import json
from pathlib import Path
from urllib.parse import urlparse

import requests


BASE_DIR = Path(__file__).resolve().parent.parent

CACHE_DIR = BASE_DIR / "cache"
CACHE_DIR.mkdir(exist_ok=True)

INFO_FILE = CACHE_DIR / "banner.json"

DEFAULT_BANNER = BASE_DIR / "assets" / "default_banner.webp"


class BannerCache:

    def __init__(self, timeout=15):
        self.timeout = timeout

    # ==========================================
    # UPDATE
    # ==========================================

    def update(self, banner_data):

        if not banner_data:
            return

        image_url = banner_data.get("image_url", "")

        if not image_url:
            return

        self.download(image_url)

    # ==========================================
    # DOWNLOAD
    # ==========================================

    def download(self, url):

        suffix = (
            Path(urlparse(url).path).suffix
            or ".png"
        )

        banner_file = CACHE_DIR / f"banner{suffix}"

        response = requests.get(
            url,
            timeout=self.timeout,
            stream=True
        )

        response.raise_for_status()

        content_type = response.headers.get(
            "Content-Type",
            ""
        )

        if not content_type.startswith("image/"):
            raise RuntimeError(
                f"Invalid banner content: {content_type}"
            )

        for old in CACHE_DIR.glob("banner.*"):
            try:
                old.unlink()
            except Exception:
                pass

        with open(banner_file, "wb") as f:
            for chunk in response.iter_content(8192):
                if chunk:
                    f.write(chunk)

        INFO_FILE.write_text(
            json.dumps(
                {"url": url},
                indent=4
            ),
            encoding="utf-8"
        )

    # ==========================================
    # IMAGE PATH
    # ==========================================

    def image_path(self):

        for file in CACHE_DIR.iterdir():

            if (
                file.stem == "banner"
                and file.suffix.lower() in (
                    ".png",
                    ".jpg",
                    ".jpeg",
                    ".webp",
                )
            ):
                return str(file.resolve())

        return str(DEFAULT_BANNER.resolve())

    # ==========================================
    # CLEAR
    # ==========================================

    def clear(self):

        for file in CACHE_DIR.glob("banner.*"):
            try:
                file.unlink()
            except Exception:
                pass

        if INFO_FILE.exists():
            INFO_FILE.unlink()