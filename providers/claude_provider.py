from .base_provider import BaseProvider

from openai import OpenAI


class ClaudeProvider(BaseProvider):

    def _run_llm(self, prompt):

        api_key = self.settings.get(
            "api_key",
            ""
        )

        if not api_key:
            raise Exception(
                "API Key kosong"
            )

        client = OpenAI(
            api_key=api_key
        )

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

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
            "Claude thumbnail image belum dibuat"
        )