from .base_provider import BaseProvider

import requests
import base64


class CloudflareProvider(BaseProvider):

    def _run_llm(self, prompt):

        api_token = self.settings.get(
            "cloudflare_api_key",
            ""
        )

        account_id = self.settings.get(
            "cloudflare_account_id",
            ""
        )

        if not api_token:
            raise Exception(
                "Cloudflare API Token kosong"
            )

        if not account_id:
            raise Exception(
                "Cloudflare Account ID kosong"
            )

        url = (
            f"https://api.cloudflare.com/client/v4/accounts/"
            f"{account_id}/ai/run/"
            "@cf/meta/llama-3.3-70b-instruct-fp8-fast"
        )

        headers = {
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        }

        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=120
        )

        data = response.json()

        if not response.ok:

            raise Exception(
                str(data)
            )

        return data["result"]["response"]

    # ==========================
    # SEO
    # ==========================

    def generate_seo(
        self,
        prompt
    ):

        return self._run_llm(
            prompt
        )

    # ==========================
    # THUMB PROMPT
    # ==========================

    def generate_thumbnail_prompt(
        self,
        keyword
    ):

        prompt = f"""
Create a professional image generation prompt
for a YouTube music thumbnail.

Keyword:
{keyword}

Requirements:

- Strong relation to keyword
- Professional thumbnail
- Ultra realistic
- Cinematic lighting
- Beautiful composition
- Vibrant colors
- Music themed
- Premium quality

No text
No words
No letters
No typography
No watermark
No logo

16:9 aspect ratio

Return ONLY the final image prompt.
"""

        return self._run_llm(
            prompt
        )

    # ==========================
    # THUMB TITLE
    # ==========================

    def generate_thumbnail_title(
        self,
        keyword
    ):

        prompt = f"""
Create a short YouTube thumbnail title.

Keyword:
{keyword}

Rules:

- Maximum 3 words
- Very catchy
- High CTR
- Easy to read
- Uppercase style

Return title only.
"""

        return self._run_llm(
            prompt
        ).strip().upper()

    # ==========================
    # THUMB IMAGE
    # ==========================

    def generate_thumbnail(
        self,
        prompt,
        output_path
    ):

        api_token = self.settings.get(
            "cloudflare_api_key",
            ""
        )

        account_id = self.settings.get(
            "cloudflare_account_id",
            ""
        )

        url = (
            f"https://api.cloudflare.com/client/v4/accounts/"
            f"{account_id}/ai/run/"
            "@cf/black-forest-labs/flux-1-schnell"
        )

        headers = {
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        }

        payload = {
            "prompt": prompt,
            "width": 1280,
            "height": 720
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=300
        )

        data = response.json()

        if not response.ok:
            raise Exception(str(data))

        image_base64 = (
            data["result"]["image"]
        )

        image_bytes = base64.b64decode(
            image_base64
        )

        with open(
            output_path,
            "wb"
        ) as f:
            f.write(image_bytes)

        return output_path