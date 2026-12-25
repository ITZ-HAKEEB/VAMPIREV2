"""Format Telegram HTML cards, retaining only markup supplied by the bot."""
from html import escape

import html
import re

# ------------------------------------------------------------------ font
_MAP = {
    "a": "ᴧ", "b": "ʙ", "c": "ᴄ", "d": "ᴅ", "e": "є", "f": "ғ", "g": "ɢ",
    "h": "ʜ", "i": "ɪ", "j": "ᴊ", "k": "ᴋ", "l": "ʟ", "m": "ᴍ", "n": "η",
    "o": "σ", "p": "ᴘ", "q": "ǫ", "r": "ʀ", "s": "s", "t": "ᴛ", "u": "ᴜ",
    "v": "ᴠ", "w": "ᴡ", "x": "x", "y": "ʏ", "z": "ᴢ",
}
_TABLE = str.maketrans({**_MAP, **{k.upper(): v for k, v in _MAP.items()}, "ᴀ":"ᴧ","ᴇ":"є","ᴏ":"σ","ɴ":"η","ᴩ":"ᴘ","ғ":"ғ"})

# parts of a string that must never be converted
_KEEP = re.compile(
    r"(<code>.*?</code>|<pre>.*?</pre>|<[^>]+>|&[#\w]+;|\{[^{}]*\}"
    r"|(?:https?|tg)://\S+|(?<![\w/])/[A-Za-z0-9_]+(?:@\w+)?|@\w+)",
    re.S,
)


def fancy(text) -> str:
    if text is None:
        return ""
    text = str(text)
    out, last = [], 0
    for m in _KEEP.finditer(text):
        out.append(text[last:m.start()].translate(_TABLE))
        out.append(m.group(0))
        last = m.end()
    out.append(text[last:].translate(_TABLE))
    return "".join(out)


def quote(text, expandable=False):
    return str(text)  # VampireMusic: keep the user-requested blockquote-free layout.


def _to_sec(t):
    try:
        if isinstance(t, (int, float)):
            return max(0, int(t))
        return sum(int(x) * 60 ** i for i, x in enumerate(reversed(str(t).split(":"))))
    except Exception:
        return 0


def _fmt(sec):
    sec = max(0, int(sec))
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def nice_duration(dur):
    """'06:30' -> '6m 30s'."""
    sec = _to_sec(dur)
    if not sec:
        return str(dur or "ʟɪᴠє")
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}h {m}m {s}s"
    return f"{m}m {s}s" if m else f"{s}s"


def stream_type_label(video=None):
    """True -> '🎬 ᴠɪᴅєσ', anything else -> '🎵 ᴧᴜᴅɪσ'."""
    return f"🎬 {fancy('Video')}" if video else f"🎵 {fancy('Audio')}"


def player_caption(link, title, dur, user=None, video=None):
    title = html.escape(str(title or "Unknown")[:60])
    link = html.escape(str(link or ""), quote=True)
    head = quote(f"<b><tg-emoji emoji-id=\"5895512435384651275\">🎶</tg-emoji> {fancy('Playback activated.')} | {fancy('Enjoy the music')} |</b>")
    body = (
        f"▫️ <b>{fancy('Melody')} :</b> <a href=\"{link}\">{title}</a>\n"
        f"▫️ <b>{fancy('Length')} :</b> {nice_duration(dur)}\n"
        f"▫️ <b>{fancy('Stream Type')} :</b> {stream_type_label(video)}"
    )
    if user:
        body += f"\n▫️ <b>{fancy('Requested by')} :</b> {html.escape(str(user))}"
    return head + "\n" + quote(body, expandable=True)


def start_caption(user, bot):
    """VampireMusic start caption."""
    head = quote(f"<b>{fancy('Salutations')} {user},</b>")
    body = "\n".join([
        f"✧ <b>{fancy('Welcome to')} {bot} — {fancy('a powerful and high-speed tg music bot')}</b>",
        f"✧ <b>{fancy('Built for smooth • stable • lag-free music streaming')}</b>",
        f"✧ <b>{fancy('Powered by an optimized youtube api for instant playback')}</b>",
        f"✧ <b>{fancy('Enjoy high quality audio with seamless control')}</b>",
        "•───────────────────•",
        f"✧ <b>{fancy('Use help to view all commands and features')}</b>",
    ])
    return head + "\n" + quote(body, expandable=True)

# Pyrogram mentions and translated queue hints already contain trusted HTML.
_TRUSTED = {
    "start_3": {1, 3},
    "start_6": {6},
    "queue_8": {0, 4},
    "admin_6": {0},
}


def render_card(strings, key, *values, video=False):
    if key == "stream_1" and len(values) >= 4:
        return player_caption(*values[:4], video=video)
    if key == "stream_2" and values:
        return (
            f"<b><tg-emoji emoji-id=\"5895512435384651275\">🔴</tg-emoji> {fancy('Live stream activated.')} | {fancy('Enjoy the music')} |</b>\n\n"
            f"▫️ <b>{fancy('Stream Type')} :</b> {stream_type_label(video)}\n"
            f"▫️ <b>{fancy('Requested by')} :</b> {escape(str(values[0]))}"
        )
    if key == "queue_4" and len(values) >= 4:
        pos, title, dur, user = values[:4]
        return (
            f"<b>✚ {fancy('Added to queue at')} #{escape(str(pos))}</b>\n\n"
            f"▫️ <b>{fancy('Melody')} :</b> {escape(str(title))}\n"
            f"▫️ <b>{fancy('Length')} :</b> {nice_duration(dur)}\n"
            f"▫️ <b>{fancy('Requested by')} :</b> {escape(str(user))}"
        )
    trusted = _TRUSTED.get(key, ())
    return strings[key].format(*(
        value if index in trusted else escape(str(value))
        for index, value in enumerate(values)
    ))
