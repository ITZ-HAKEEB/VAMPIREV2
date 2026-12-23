from ClassyMusic.utils.ui import button as InlineKeyboardButton
from roohifont import _fmt, _to_sec
from ClassyMusic.utils.formatters import time_to_seconds
from ClassyMusic import app
from config import SUPPORT_CHANNEL, SUPPORT_CHAT

def track_markup(_, videoid, user_id, channel, fplay):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["P_B_1"],
                callback_data=f"MusicStream {videoid}|{user_id}|a|{channel}|{fplay}",
            ),
            InlineKeyboardButton(
                text=_["P_B_2"],
                callback_data=f"MusicStream {videoid}|{user_id}|v|{channel}|{fplay}",
            ),
        ],
        [
            InlineKeyboardButton(
                text=_["CLOSE_BUTTON"],
                callback_data=f"forceclose {videoid}|{user_id}",
            )
        ],
    ]
    return buttons


MORE_OPEN = set()


def _now(chat_id):
    from ClassyMusic.misc import db
    queue = db.get(int(chat_id)) or []
    return (queue[0].get("played", 0), queue[0].get("dur", "00:00")) if queue else (0, "00:00")


def progress_bar(played, dur, size=9):
    p, d = _to_sec(played), _to_sec(dur)
    pos = max(0, min(size, int(size * p / d))) if d else 0
    return f"{_fmt(p)} {'—' * pos}●{'—' * (size-pos)} {_fmt(d) if d else dur}"


def autoplay_row(chat_id):
    from ClassyMusic.utils.database import autoplay
    on = bool(autoplay.get(int(chat_id)))
    return [InlineKeyboardButton(
        text=f"♫ Autoplay: {'ON ✅' if on else 'OFF ❌'}",
        callback_data=f"AUTOPLAY_TOGGLE|{chat_id}",
    )]


def stream_markup_timer(_, chat_id, played=None, dur=None, more=False):
    if played is None or dur is None:
        p, d = _now(chat_id)
        played = p if played is None else played
        dur = d if dur is None else dur
    rows = []
    if _to_sec(dur):
        rows.append([InlineKeyboardButton(progress_bar(played, dur), callback_data="GetTimer")])
    if more:
        rows.extend([
            [InlineKeyboardButton("↻ Loop", callback_data=f"ADMIN Loop|{chat_id}"),
             InlineKeyboardButton("⇄ Shuffle", callback_data=f"ADMIN Shuffle|{chat_id}"),
             InlineKeyboardButton("Speed", callback_data=f"ADMIN Speed|{chat_id}")],
            autoplay_row(chat_id),
            [InlineKeyboardButton("Updates", url=SUPPORT_CHANNEL), InlineKeyboardButton("Support", url=SUPPORT_CHAT)],
            [InlineKeyboardButton("Back ⟲", callback_data=f"ADMIN Back|{chat_id}")],
        ])
        return rows
    rows.extend([
        [
            InlineKeyboardButton("▷", callback_data=f"ADMIN Resume|{chat_id}"),
            InlineKeyboardButton("II", callback_data=f"ADMIN Pause|{chat_id}"),
            InlineKeyboardButton("↻", callback_data=f"ADMIN Replay|{chat_id}"),
            InlineKeyboardButton("‣‣I", callback_data=f"ADMIN Skip|{chat_id}"),
            InlineKeyboardButton("▢", callback_data=f"ADMIN Stop|{chat_id}"),
        ],
        [
            InlineKeyboardButton("-15ˢ", callback_data=f"ADMIN SeekBack|{chat_id}"),
            InlineKeyboardButton("More", callback_data=f"ADMIN More|{chat_id}"),
            InlineKeyboardButton("15ˢ+", callback_data=f"ADMIN SeekForward|{chat_id}"),
        ],
        [InlineKeyboardButton("Updates", url=SUPPORT_CHANNEL), InlineKeyboardButton("Support", url=SUPPORT_CHAT)],
        autoplay_row(chat_id),
        [InlineKeyboardButton("Close", callback_data="close")],
    ])
    return rows


def stream_markup(_, chat_id):
    return stream_markup_timer(_, chat_id)


def playlist_markup(_, videoid, user_id, ptype, channel, fplay):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["P_B_1"],
                callback_data=f"AnonyPlaylists {videoid}|{user_id}|{ptype}|a|{channel}|{fplay}",
            ),
            InlineKeyboardButton(
                text=_["P_B_2"],
                callback_data=f"AnonyPlaylists {videoid}|{user_id}|{ptype}|v|{channel}|{fplay}",
            ),
        ],
        [
            InlineKeyboardButton(
                text=_["CLOSE_BUTTON"],
                callback_data=f"forceclose {videoid}|{user_id}",
            ),
        ],
    ]
    return buttons


def livestream_markup(_, videoid, user_id, mode, channel, fplay):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["P_B_3"],
                callback_data=f"LiveStream {videoid}|{user_id}|{mode}|{channel}|{fplay}",
            ),
        ],
        [
            InlineKeyboardButton(
                text=_["CLOSE_BUTTON"],
                callback_data=f"forceclose {videoid}|{user_id}",
            ),
        ],
    ]
    return buttons


def slider_markup(_, videoid, user_id, query, query_type, channel, fplay):
    query = f"{query[:20]}"
    buttons = [
        [
            InlineKeyboardButton(
                text=_["P_B_1"],
                callback_data=f"MusicStream {videoid}|{user_id}|a|{channel}|{fplay}",
            ),
            InlineKeyboardButton(
                text=_["P_B_2"],
                callback_data=f"MusicStream {videoid}|{user_id}|v|{channel}|{fplay}",
            ),
        ],
        [
            InlineKeyboardButton(
                text="◁",
                callback_data=f"slider B|{query_type}|{query}|{user_id}|{channel}|{fplay}",
            ),
            InlineKeyboardButton(
                text=_["CLOSE_BUTTON"],
                callback_data=f"forceclose {query}|{user_id}",
            ),
            InlineKeyboardButton(
                text="▷",
                callback_data=f"slider F|{query_type}|{query}|{user_id}|{channel}|{fplay}",
            ),
        ],
    ]
    return buttons
