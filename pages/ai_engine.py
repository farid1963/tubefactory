from openai import OpenAI

from google import genai
from io import BytesIO
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

from providers.provider_factory import ProviderFactory

from PIL import ImageFilter

import os
import requests
import base64
import random

from pages.settings_manager import (
    load_settings
)

def calculate_seo_score(
    title,
    description,
    hashtags
):

    score = 0

    # TITLE

    if len(title) >= 50:
        score += 30

    elif len(title) >= 30:
        score += 20

    # DESCRIPTION

    if len(description) >= 200:
        score += 30

    elif len(description) >= 100:
        score += 20

    # HASHTAGS

    tag_count = hashtags.count("#")

    if tag_count >= 10:
        score += 40

    elif tag_count >= 5:
        score += 25

    return min(
        score,
        100
    )


def generate_seo(
    keyword,
    quality
):

    settings = load_settings()
    
    preset = settings.get(
        "seo_preset",
        "Balanced"
    )

    preset_instruction = {

        "Balanced":
            "Create balanced SEO.",

        "Maximum SEO":
            "Maximize search ranking and keyword coverage.",

        "Viral":
            "Focus on CTR, curiosity, emotional triggers and clicks.",

        "Long Form":
            "Optimize for long videos and watch time.",

        "Meditation Music":
            "Focus on meditation, mindfulness, healing, relaxation keywords.",

        "Sleep Music":
            "Focus on sleep, deep sleep, insomnia relief, calm night keywords.",

        "Relaxing Music":
            "Focus on relaxing, stress relief, peaceful atmosphere keywords."

    }.get(
        preset,
        "Create balanced SEO."
    )

    prompt = f"""
    Generate YouTube SEO.

    SEO Strategy:
    {preset_instruction}

    Keyword:
    {keyword}

    Quality:
    {quality}

    Requirements:

    - Create highly optimized SEO title
    - Create SEO description
    - Create SEO hashtags
    - Do not generate SEO score
    - Focus on the selected SEO strategy

    Return format:

    SEO TITLE

    SEO DESCRIPTION

    SEO HASHTAGS
    """

    provider_name = settings.get(
        "ai_provider",
        "Gemini"
    )

    provider = ProviderFactory.create(
        provider_name,
        settings
    )

    result = provider.generate_seo(
        prompt
    )
    
    title = ""
    description = ""
    hashtags = ""

    lines = result.splitlines()

    for line in lines:

        if "TITLE" in line.upper():
            title = line

        elif "DESCRIPTION" in line.upper():
            description = line

        elif "#" in line:
            hashtags += line + " "

    score = calculate_seo_score(
        title,
        description,
        hashtags
    )

    result += f"\n\nSEO SCORE\n{score}/100"

    return result
     
def generate_thumbnail_title_ai(
    keyword
):

    settings = load_settings()

    provider_name = settings.get(
        "image_provider",
        "Cloudflare AI"
    )

    provider = ProviderFactory.create(
        provider_name,
        settings
    )

    prompt = f"""
    Create a YouTube thumbnail title.

    Keyword:
    {keyword}

    Rules:

    - Maximum 2 to 5 words
    - Very high CTR
    - Curiosity driven
    - Easy to read on mobile
    - ALL CAPS style
    - No quotation marks
    - Return only the title text
    """

    return provider.generate_thumbnail_title(
        prompt
    ).strip()

def generate_gemini_thumbnail(
    prompt,
    output_path,
    api_key
):

    client = genai.Client(
        api_key=api_key
    )

    response = client.models.generate_images(
        model="imagen-4.0-generate-001",
        prompt=prompt
    )

    image = response.generated_images[0].image

    image.save(
        output_path
    )

    return output_path
    
def add_thumbnail_text(
    image_path,
    text
):

    import os
    import random

    img = Image.open(
        image_path
    ).convert("RGB")

    draw = ImageDraw.Draw(
        img
    )

    width, height = img.size

    # =====================
    # FONT
    # =====================

    font_candidates = [

        "fonts/Anton-Regular.ttf",
        "fonts/BebasNeue-Regular.ttf",
        "fonts/Bangers-Regular.ttf",
        "fonts/LuckiestGuy-Regular.ttf",
        "arialbd.ttf"

    ]

    selected_font = "arialbd.ttf"

    for font_path in font_candidates:

        if os.path.exists(font_path):

            selected_font = font_path
            break

    try:

        font_big = ImageFont.truetype(
            selected_font,
            int(height * 0.12)
        )

        font_small = ImageFont.truetype(
            selected_font,
            int(height * 0.08)
        )

    except:

        font_big = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # =====================
    # TITLE SPLIT
    # =====================

    words = text.upper().split()

    if len(words) >= 3:

        line1 = words[0]

        line2 = " ".join(
            words[1:]
        )

    elif len(words) == 2:

        line1 = words[0]
        line2 = words[1]

    else:

        line1 = ""
        line2 = text.upper()

    # =====================
    # SAFE POSITIONS
    # =====================

    positions = [

        (0.05, 0.08),
        (0.05, 0.25),
        (0.05, 0.50),

        (0.55, 0.08),
        (0.55, 0.25)

    ]

    px, py = random.choice(
        positions
    )

    x = int(width * px)
    y = int(height * py)

    # =====================
    # COLORS
    # =====================

    colors = [

        "#FFFFFF",
        "#FFD400",
        "#FFB300",
        "#00E5FF",
        "#FF4FA3"

    ]

    color_main = random.choice(
        colors
    )

    # =====================
    # SHADOW + OUTLINE
    # =====================

    def draw_text(
        text_value,
        tx,
        ty,
        font,
        color
    ):

        draw.text(

            (
                tx + 6,
                ty + 6
            ),

            text_value,

            font=font,

            fill=(0, 0, 0)

        )

        for dx in range(-3, 4):
            for dy in range(-3, 4):

                if dx == 0 and dy == 0:
                    continue

                draw.text(

                    (
                        tx + dx,
                        ty + dy
                    ),

                    text_value,

                    font=font,

                    fill="black"

                )

        draw.text(

            (
                tx,
                ty
            ),

            text_value,

            font=font,

            fill=color

        )

    # =====================
    # LINE 1
    # =====================

    if line1:

        draw_text(

            line1,

            x,

            y,

            font_small,

            "white"

        )

        y += int(
            height * 0.08
        )

    # =====================
    # LINE 2
    # =====================

    draw_text(

        line2,

        x,

        y,

        font_big,

        color_main

    )

    img.save(

        image_path,

        quality=95

    )

def generate_thumbnail_image(
    prompt,
    output_path
):

    settings = load_settings()

    provider_name = settings.get(
        "image_provider",
        "Cloudflare AI"
    )

    provider = ProviderFactory.create(
        provider_name,
        settings
    )

    return provider.generate_thumbnail(
        prompt,
        output_path
    )
