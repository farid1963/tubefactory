import json
import os


SETTINGS_FILE = "settings.json"


DEFAULT_SETTINGS = {

    "ai_provider": "GPT",

    "image_provider": "Cloudflare AI",

    "gpt_api_key": "",

    "gemini_api_key": "",

    "cloudflare_api_key": "",

    "cloudflare_account_id": "",

    "seo_preset": "Balanced",

    "music_folder": "",

    "video_folder": "",

    "thumbnail_folder": "",

    "output_folder": ""

}


def load_settings():

    if not os.path.exists(
        SETTINGS_FILE
    ):

        return DEFAULT_SETTINGS.copy()

    try:

        with open(
            SETTINGS_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        for key, value in DEFAULT_SETTINGS.items():

            if key not in data:

                data[key] = value

        return data

    except Exception:

        return DEFAULT_SETTINGS.copy()


def save_settings(data):

    current = load_settings()

    current.update(data)

    with open(
        SETTINGS_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            current,
            f,
            indent=4,
            ensure_ascii=False
        )