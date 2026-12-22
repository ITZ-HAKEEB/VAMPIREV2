from html import escape

from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from ClassyMusic import app
from ClassyMusic.core.log_group import send_log


async def log_membership(message, action, label):
    user = message.from_user if not message.sender_chat else None
    actor = user.mention if user else "Anonymous Admin"
    keyboard = None
    if user:
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton(user.first_name, user_id=user.id)]
        ])
    chat = message.chat
    handle = f"@{chat.username}" if chat.username else "Private"
    await send_log(
        app,
        f"<blockquote><b>{action}</b></blockquote>\n"
        f"<blockquote>{escape(chat.title or '')} · {handle}\n"
        f"<code>{chat.id}</code>\n{label} · {actor}</blockquote>",
        reply_markup=keyboard,
    )


@app.on_message(filters.new_chat_members, group=-2)
async def on_new_chat_members(client, message):
    if any(user.id == client.id for user in message.new_chat_members):
        await log_membership(message, "New Group", "Added by")


@app.on_message(filters.left_chat_member)
async def on_left_chat_member(client, message):
    if message.left_chat_member.id == client.id:
        await log_membership(message, "Left Group", "Removed by")
