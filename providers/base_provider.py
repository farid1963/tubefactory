class BaseProvider:

    def __init__(self, settings):
        self.settings = settings

    # SEO

    def generate_seo(self, prompt):
        raise NotImplementedError

    # Thumbnail Prompt

    def generate_thumbnail_prompt(self, keyword):
        raise NotImplementedError

    # Thumbnail Title

    def generate_thumbnail_title(self, keyword):
        raise NotImplementedError

    # Thumbnail Image

    def generate_thumbnail(self, prompt, output_path):
        raise NotImplementedError