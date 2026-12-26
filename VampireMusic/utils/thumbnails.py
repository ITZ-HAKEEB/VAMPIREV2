#
# Copyright (C) 2021-2022 by TeamYukki@Github, < https://github.com/TeamYukki >.
#
# This file is part of < https://github.com/TeamYukki/YukkiMusicBot > project,
# and is released under the "GNU v3.0 License Agreement".
# Please see < https://github.com/TeamYukki/YukkiMusicBot/blob/master/LICENSE >
#
# All rights reserved.

import asyncio
import hashlib
import logging
import os
import re
import tempfile
import textwrap
from io import BytesIO
from pathlib import Path
from urllib.parse import urlparse

import aiohttp
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from VampireMusic.utils.playercard import render_card as render_player_card

import config
from config import YOUTUBE_IMG_URL

MUSIC_BOT_NAME = getattr(config, "MUSIC_BOT_NAME", "Vampire Music")
ASSETS = Path(__file__).resolve().parents[1] / "assets"
LOGGER = logging.getLogger(__name__)
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
CACHE = Path("cache")


def _font(name, size):
    try:
        return ImageFont.truetype(str(ASSETS / name), size)
    except OSError:
        try:
            return ImageFont.truetype("DejaVuSans.ttf", size)
        except OSError:
            return ImageFont.load_default()


def _save_image(image, path):
    CACHE.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=CACHE, suffix=".png", delete=False) as tmp:
        name = tmp.name
    try:
        image.convert("RGB").save(name, format="PNG")
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.remove(name)
    return str(path)


def changeImageSize(maxWidth, maxHeight, image):
    widthRatio = maxWidth / image.size[0]
    heightRatio = maxHeight / image.size[1]
    newWidth = int(widthRatio * image.size[0])
    newHeight = int(heightRatio * image.size[1])
    return image.resize((newWidth, newHeight))


def render_thumb(youtube, videoid, title, duration, views, channel, played_by="Unknown"):
    return _save_image(render_player_card(youtube, title, played_by, duration), CACHE / f"{videoid}.png")


def _valid_cache(path):
    try:
        with Image.open(path) as image:
            image.verify()
        return True
    except Exception:
        return False


def _cover_from_bytes(data):
    with Image.open(BytesIO(data)) as image:
        image.load()
        return image.convert("RGB")


async def _download_cover(videoid, thumbnail=None):
    urls = []
    if isinstance(thumbnail, str):
        parsed = urlparse(thumbnail)
        if parsed.scheme == "https" and parsed.hostname in {"i.ytimg.com", "img.youtube.com", "i9.ytimg.com"}:
            urls.append(thumbnail)
    urls.extend([
        f"https://i.ytimg.com/vi/{videoid}/hqdefault.jpg",
        f"https://img.youtube.com/vi/{videoid}/mqdefault.jpg",
        f"https://i.ytimg.com/vi/{videoid}/default.jpg",
    ])
    timeout = aiohttp.ClientTimeout(total=5, connect=3)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        for url in dict.fromkeys(urls):
            try:
                async with session.get(url, headers={"User-Agent": "Mozilla/5.0"}) as response:
                    if response.status != 200:
                        continue
                    data = bytearray()
                    async for chunk in response.content.iter_chunked(65536):
                        data.extend(chunk)
                        if len(data) > 5 * 1024 * 1024:
                            break
                    if not data or len(data) > 5 * 1024 * 1024:
                        continue
                cover = await asyncio.to_thread(_cover_from_bytes, data)
                if cover.width >= 100 and cover.height >= 60:
                    return cover
            except Exception as exc:
                LOGGER.debug("Thumbnail CDN request failed: %s", type(exc).__name__)
    return None


def _fallback_cover():
    cover = Image.new("RGB", (640, 360), "#18243d")
    draw = ImageDraw.Draw(cover)
    draw.ellipse((225, 84, 415, 274), fill="#334a70", outline="#819ac1", width=5)
    draw.polygon([(303, 126), (303, 232), (372, 179)], fill="white")
    return cover


async def gen_thumb(videoid, title=None, duration=None, thumbnail=None, played_by="Unknown"):
    videoid = str(videoid)
    if not VIDEO_ID.fullmatch(videoid):
        return YOUTUBE_IMG_URL
    requester_key = hashlib.sha256(str(played_by or "Unknown").encode("utf-8", errors="ignore")).hexdigest()[:10]
    cache_path = CACHE / f"{videoid}_{requester_key}_roohi_v2.png"
    if cache_path.is_file() and await asyncio.to_thread(_valid_cache, cache_path):
        return str(cache_path)

    views, channel = "Unknown", "Unknown"
    # A play request already has metadata. Do not make another fragile search
    # a prerequisite for downloading the actual YouTube cover.
    if not title or not duration:
        try:
            from VampireMusic.platforms.Youtube import _search_tracks
            tracks = await asyncio.wait_for(_search_tracks(videoid, limit=1), timeout=5)
            track = next((t for t in tracks if t.get("vidid") == videoid), {})
            title = title or track.get("title")
            duration = duration or track.get("duration_min")
            thumbnail = thumbnail or track.get("thumb")
            channel = track.get("channel") or channel
            views = track.get("views") or views
        except Exception as exc:
            LOGGER.debug("Thumbnail metadata unavailable: %s", type(exc).__name__)

    title = str(title or "Now Playing")
    duration = str(duration or "Unknown")
    cover = await _download_cover(videoid, thumbnail)
    if cover is None:
        # Never depend on an external placeholder image when the CDN is down.
        # Avoid caching this under the real video ID so the next request retries.
        LOGGER.warning("YouTube cover unavailable for %s; using local placeholder", videoid)
        fallback_id = f"{videoid}_{requester_key}_fallback_v2"
        fallback = _fallback_cover()
        try:
            return await asyncio.to_thread(
                render_thumb, fallback, fallback_id, title, duration, str(views), str(channel), played_by
            )
        except Exception:
            return await asyncio.to_thread(_save_image, fallback, CACHE / f"{fallback_id}.png")

    try:
        return await asyncio.to_thread(
            render_thumb, cover, f"{videoid}_{requester_key}_roohi_v2", title, duration, str(views), str(channel), played_by
        )
    except Exception as exc:
        LOGGER.warning("Thumbnail card failed for %s: %s; sending original cover", videoid, exc)
        return await asyncio.to_thread(_save_image, cover, cache_path)


async def get_thumb(videoid, title=None, duration=None, thumbnail=None, played_by="Unknown"):
    return await gen_thumb(videoid, title=title, duration=duration, thumbnail=thumbnail, played_by=played_by)
