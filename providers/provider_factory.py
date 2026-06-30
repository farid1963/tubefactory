from .claude_provider import ClaudeProvider
from .gemini_provider import GeminiProvider
from .cloudflare_provider import CloudflareProvider
from .groq_provider import GroqProvider
from .pollinations_provider import PollinationsProvider


class ProviderFactory:

    @staticmethod
    def create(provider_name, settings):

        providers = {
            "Claude": ClaudeProvider,
            "Gemini": GeminiProvider,
            "Cloudflare AI": CloudflareProvider,
            "Groq": GroqProvider,
            "Pollinations": PollinationsProvider
        }

        provider_class = providers.get(
            provider_name,
            ClaudeProvider
        )

        return provider_class(settings)