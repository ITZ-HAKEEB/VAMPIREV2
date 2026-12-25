
from html import escape

from VampireMusic import app
from VampireMusic.core.log_group import send_log
from VampireMusic.utils.database import is_on_off
from config import LOGGER_ID


async def play_logs(message, streamtype):
    if message.chat.id == LOGGER_ID or not await is_on_off(2):
        return
    user = message.from_user
    if message.sender_chat or not user:
        requester = "Anonymous Admin"
    else:
        username = f"@{user.username}" if user.username else "—"
        requester = f"{user.mention} · <code>{user.id}</code> · {username}"
    parts = (message.text or message.caption or "").split(None, 1)
    query = parts[1] if len(parts) > 1 else "Replied media"
    chat = message.chat
    handle = f"@{chat.username}" if chat.username else "Private"
    await send_log(
        app,
        f"<b>♫ {app.mention} · Play Log</b>\n"
        f"<b>Chat</b> · {escape(chat.title or '')} · {handle}\n"
        f"<b>Chat ID</b> · <code>{chat.id}</code>\n"
        f"<b>Requested by</b> · {requester}\n"
        f"<b>Query</b> · {escape(query[:500])}\n"
        f"<b>Source</b> · {escape(str(streamtype))}",
    )


async def autoplay_logs(chat_id, title, duration="—", streamtype="Autoplay", chat_title=None):
    chat_id = int(chat_id)
    if chat_id == LOGGER_ID or not await is_on_off(2):
        return
    handle = "Private"
    if not chat_title:
        try:
            chat = await app.get_chat(chat_id)
            chat_title = chat.title or str(chat_id)
            handle = f"@{chat.username}" if chat.username else "Private"
        except Exception:
            chat_title = str(chat_id)
    await send_log(
        app,
        f"<b>♫ {app.mention} · Autoplay Log</b>\n"
        f"<b>Chat</b> · {escape(chat_title)} · {handle}\n"
        f"<b>Chat ID</b> · <code>{chat_id}</code>\n"
        f"<b>Requested by</b> · Autoplay\n"
        f"<b>Track</b> · {escape(str(title)[:500])}\n"
        f"<b>Duration</b> · {escape(str(duration))}\n"
        f"<b>Source</b> · {escape(str(streamtype))}",
    )
