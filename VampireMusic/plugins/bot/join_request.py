# =======================================================
# JOIN REQUEST -> PRIVATE WELCOME
# Adapted for VampireMusic
# =======================================================

import html
import logging

from pyrogram import enums
from pyrogram.types import ChatJoinRequest, InlineKeyboardMarkup\nfrom VampireMusic.utils.ui import button as InlineKeyboardButton

import config
from VampireMusic import app
from VampireMusic.utils.database import get_lang
from strings import get_string

LOGGER = logging.getLogger(__name__)


@app.on_chat_join_request()
async def join_request_welcome(client, request: ChatJoinRequest):
    """Send a private welcome message when a user requests to join a chat."""
    user = request.from_user
    if not user:
        return

    # Telegram's join-request private-chat id is preferred when available.
    user_chat_id = getattr(request, "user_chat_id", None) or user.id

    try:
        try:
            language = await get_lang(request.chat.id)
            _ = get_string(language)
        except Exception:
            _ = get_string("en")

        group_title = html.escape(request.chat.title or "this group")
        caption = (
            f"<b>❏ Welcome, {user.mention} 🇮🇳</b>\n\n"
            f"Your request to join <b>{group_title}</b> has been received. ✅\n\n"
            f"Enjoy unlimited music and vibes! 🎧\n\n"
            f"❏ High-quality music 🎶\n"
            f"❏ Fast and smooth playback ♡\n"
            f"❏ Stable music experience ✨\n\n"
            f"Use /start to begin."
        )

        keyboard = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        text=_.get("S_B_6", "Channel"),
                        url=config.SUPPORT_CHANNEL,
                    ),
                    InlineKeyboardButton(
                        text=_.get("S_B_9", "Support"),
                        url=config.SUPPORT_CHAT,
                    ),
                ]
            ]
        )

        photo = getattr(config, "START_IMG_URL", None)
        if photo:
            await client.send_photo(
                chat_id=user_chat_id,
                photo=photo,
                caption=caption,
                parse_mode=enums.ParseMode.HTML,
                reply_markup=keyboard,
            )
        else:
            await client.send_message(
                chat_id=user_chat_id,
                text=caption,
                parse_mode=enums.ParseMode.HTML,
                reply_markup=keyboard,
                disable_web_page_preview=True,
            )

        LOGGER.info(
            "Join-request welcome sent to user %s for chat %s",
            user.id,
            request.chat.id,
        )

    except Exception:
        LOGGER.exception(
            "Failed to send join-request welcome to user %s for chat %s",
            user.id,
            request.chat.id,
        )
