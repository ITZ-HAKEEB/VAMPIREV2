from html import escape

from ClassyMusic import app
from ClassyMusic.core.log_group import send_log
from ClassyMusic.utils.database import is_on_off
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
        f"<blockquote><b>♫ {app.mention} · Play Log</b></blockquote>\n"
        f"<blockquote><b>Chat</b> · {escape(chat.title or '')} · {handle}\n"
        f"<b>Chat ID</b> · <code>{chat.id}</code>\n"
        f"<b>Requested by</b> · {requester}\n"
        f"<b>Query</b> · {escape(query[:500])}\n"
        f"<b>Source</b> · {escape(str(streamtype))}</blockquote>",
    )
