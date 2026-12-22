#
# Copyright (C) 2021-2022 by TeamYukki@Github, < https://github.com/TeamYukki >.
#
# This file is part of < https://github.com/TeamYukki/YukkiMusicBot > project,
# and is released under the "GNU v3.0 License Agreement".
# Please see < https://github.com/TeamYukki/YukkiMusicBot/blob/master/LICENSE >
#
# All rights reserved.

import os
import re
import textwrap

import aiofiles
import aiohttp
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
from youtubesearchpython.__future__ import VideosSearch

import config
from config import YOUTUBE_IMG_URL

MUSIC_BOT_NAME = getattr(config, "MUSIC_BOT_NAME", "Classy Music")
ASSETS = "ClassyMusic/assets"


def changeImageSize(maxWidth, maxHeight, image):
    widthRatio = maxWidth / image.size[0]
    heightRatio = maxHeight / image.size[1]
    newWidth = int(widthRatio * image.size[0])
    newHeight = int(heightRatio * image.size[1])
    return image.resize((newWidth, newHeight))


def render_thumb(youtube, videoid, title, duration, views, channel):
    """Yukki 'NOW PLAYING' card built from an already-loaded cover image."""
    image1 = changeImageSize(1280, 720, youtube)
    image2 = image1.convert("RGBA")
    background = image2.filter(filter=ImageFilter.BoxBlur(30))
    background = ImageEnhance.Brightness(background).enhance(0.6)

    # Square-crop the cover first: the 500px logo box must stay inside the image.
    w, h = youtube.size
    side = min(w, h)
    square = youtube.crop(((w - side) / 2, (h - side) / 2, (w + side) / 2, (h + side) / 2))
    logo = square.resize((500, 500))
    logo.thumbnail((520, 520), Image.LANCZOS)
    logo = ImageOps.expand(logo, border=15, fill="white")
    background.paste(logo, (50, 100))

    draw = ImageDraw.Draw(background)
    font = ImageFont.truetype(f"{ASSETS}/font2.ttf", 40)
    font2 = ImageFont.truetype(f"{ASSETS}/font2.ttf", 70)
    arial = ImageFont.truetype(f"{ASSETS}/font2.ttf", 30)
    name_font = ImageFont.truetype(f"{ASSETS}/font.ttf", 30)

    draw.text((5, 5), f"{MUSIC_BOT_NAME}", fill="white", font=name_font)
    draw.text(
        (600, 150),
        "NOW PLAYING",
        fill="white",
        stroke_width=2,
        stroke_fill="white",
        font=font2,
    )
    for j, line in enumerate(textwrap.wrap(title, width=32)[:2]):
        draw.text(
            (600, 280 + 60 * j),
            line,
            fill="white",
            stroke_width=1,
            stroke_fill="white",
            font=font,
        )
    draw.text((600, 450), f"Views : {views[:23]}", (255, 255, 255), font=arial)
    draw.text((600, 500), f"Duration : {duration[:23]} Mins", (255, 255, 255), font=arial)
    draw.text((600, 550), f"Channel : {channel}", (255, 255, 255), font=arial)

    out = f"cache/{videoid}.png"
    background.save(out)
    return out


async def gen_thumb(videoid):
    if os.path.isfile(f"cache/{videoid}.png"):
        return f"cache/{videoid}.png"

    url = f"https://www.youtube.com/watch?v={videoid}"
    try:
        results = VideosSearch(url, limit=1)
        title, duration, views, channel, thumbnail = (
            "Unsupported Title", "Unknown Mins", "Unknown Views", "Unknown Channel", None,
        )
        for result in (await results.next())["result"]:
            title = re.sub(r"\W+", " ", result.get("title") or "Unsupported Title").title()
            duration = result.get("duration") or "Unknown Mins"
            thumbnail = result["thumbnails"][0]["url"].split("?")[0]
            views = (result.get("viewCount") or {}).get("short") or "Unknown Views"
            channel = (result.get("channel") or {}).get("name") or "Unknown Channel"

        thumb_path = f"cache/thumb{videoid}.png"
        async with aiohttp.ClientSession() as session:
            async with session.get(thumbnail) as resp:
                if resp.status == 200:
                    f = await aiofiles.open(thumb_path, mode="wb")
                    await f.write(await resp.read())
                    await f.close()

        youtube = Image.open(thumb_path)
        out = render_thumb(youtube, videoid, title, duration, views, channel)
        try:
            os.remove(thumb_path)
        except OSError:
            pass
        return out
    except Exception:
        return YOUTUBE_IMG_URL


async def get_thumb(videoid):
    return await gen_thumb(videoid)
