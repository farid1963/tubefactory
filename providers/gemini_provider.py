from .base_provider import BaseProvider

from google import genai


class GeminiProvider(BaseProvider):

    def _run_llm(self, prompt):

        api_key = self.settings.get(
            "api_key",
            ""
        )

        if not api_key:
            raise Exception(
                "API Key kosong"
            )

        client = genai.Client(
            api_key=api_key
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    def generate_seo(
        self,
        prompt
    ):
        return self._run_llm(prompt)

    def generate_thumbnail_prompt(
        self,
        keyword
    ):

        prompt = f"""
Create a professional image generation prompt
for a YouTube music thumbnail.

Keyword:
{keyword}

Return ONLY the final image prompt.
"""

        return self._run_llm(prompt)

    def generate_thumbnail_title(
        self,
        keyword
    ):

        prompt = f"""
Create a short YouTube thumbnail title.

Keyword:
{keyword}

Maximum 3 words.
Return title only.
"""

        return self._run_llm(
            prompt
        ).strip().upper()

    def generate_thumbnail(
        self,
        prompt,
        output_path
    ):
        raise Exception(
            "Gemini thumbnail image belum dipindahkan"
        )