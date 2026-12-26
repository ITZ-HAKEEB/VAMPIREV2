# Copyright (C) 2026 by Kanha-Team@Github
# Adapted for VampireMusic. Licensed under GNU GPL v3.0.

from pyrogram import filters
from pyrogram.enums import ChatType

from config import OWNER_ID
from VampireMusic import app
from VampireMusic.utils.database import get_assistant


@app.on_message(filters.command("gadd") & filters.user(OWNER_ID))
async def add_bot_to_current_chat(client, message):
    """Add the specified bot to the current group only.

    This deliberately does not iterate over the assistant account's dialogs.
    """
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) != 2 or not parts[1].strip():
        await message.reply_text(
            "**❍ Invalid command format. Use:** `/gadd @BotUsername`"
        )
        return

    if message.chat.type not in (ChatType.GROUP, ChatType.SUPERGROUP):
        await message.reply_text("**❍ Use this command in the group where you want to add the bot.**")
        return

    bot_username = parts[1].strip()
    if not bot_username.startswith("@"):
        bot_username = f"@{bot_username}"

    status = await message.reply_text("**❍ Checking bot and assistant account...**")

    try:
        assistant = await get_assistant(message.chat.id)
        target_bot = await app.get_users(bot_username)

        await assistant.add_chat_members(message.chat.id, target_bot.id)

        await status.edit_text(
            f"**❍ {bot_username} was added to this group successfully.**\n\n"
            f"**➥ Group:** {message.chat.title or message.chat.id}\n"
            f"**➥ Added by:** @{assistant.me.username if assistant.me else 'assistant'}"
        )
    except Exception as exc:
        await status.edit_text(
            f"**❍ Could not add {bot_username}.**\n\n"
            f"**Reason:** `{str(exc)[:700]}`"
        )
