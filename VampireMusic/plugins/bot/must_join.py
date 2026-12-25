# =======================================================
# MUST JOIN / FORCE SUBSCRIBE
# Requires users to join the configured updates channel.
# =======================================================

import logging

from pyrogram import StopPropagation, filters
from pyrogram.enums import ChatMemberStatus, ParseMode
from pyrogram.errors import ChatAdminRequired, UserNotParticipant
from pyrogram.types import InlineKeyboardMarkup

import config
from VampireMusic import app
from VampireMusic.utils.ui import button

LOGGER = logging.getLogger(__name__)

MUST_JOIN_CHANNEL = getattr(config, "MUST_JOIN_CHANNEL", "@JERRY_UPDATES")
JOIN_CHANNEL_URL = getattr(config, "SUPPORT_CHANNEL", "https://t.me/JERRY_UPDATES")


def _is_member(member):
    if member.status in (
        ChatMemberStatus.OWNER,
        ChatMemberStatus.ADMINISTRATOR,
        ChatMemberStatus.MEMBER,
    ):
        return True
    return (
        member.status == ChatMemberStatus.RESTRICTED
        and bool(getattr(member, "is_member", False))
    )


async def check_membership(client, user_id: int) -> bool:
    try:
        member = await client.get_chat_member(MUST_JOIN_CHANNEL, user_id)
        return _is_member(member)
    except UserNotParticipant:
        return False


def _join_keyboard():
    return InlineKeyboardMarkup(
        [
            [button("✚ JOIN CHANNEL", url=JOIN_CHANNEL_URL, style="success")],
            [button("✓ VERIFY JOIN", callback_data="mustjoin_verify", style="primary")],
        ]
    )


async def _send_join_prompt(message):
    text = (
        "<b>ᴠᴀᴍᴘɪʀᴇ ᴍᴜsɪᴄ — ᴍᴜsᴛ ᴊᴏɪɴ</b>\n\n"
        "Bot use karne se pehle hamara updates channel join karein.\n"
        "Join karne ke baad <b>VERIFY JOIN</b> dabayein."
    )
    photo = getattr(config, "START_IMG_URL", None)
    if photo:
        await message.reply_photo(
            photo=photo,
            caption=text,
            parse_mode=ParseMode.HTML,
            reply_markup=_join_keyboard(),
        )
    else:
        await message.reply_text(
            text,
            parse_mode=ParseMode.HTML,
            reply_markup=_join_keyboard(),
            disable_web_page_preview=True,
        )


@app.on_message(filters.incoming & filters.private, group=-1)
async def must_join_guard(client, message):
    if not message.from_user or message.from_user.is_bot:
        return
    try:
        if await check_membership(client, message.from_user.id):
            return
        await _send_join_prompt(message)
        await message.stop_propagation()
    except StopPropagation:
        raise
    except ChatAdminRequired:
        LOGGER.exception(
            "Must-join check cannot run: add the bot as an administrator in %s",
            MUST_JOIN_CHANNEL,
        )
        await message.reply_text(
            "Must-join verification is temporarily unavailable. "
            "Please contact the bot owner."
        )
        await message.stop_propagation()
    except Exception:
        LOGGER.exception("Must-join check failed for user %s", message.from_user.id)


@app.on_callback_query(filters.regex("^mustjoin_verify$"))
async def must_join_verify(client, query):
    try:
        if await check_membership(client, query.from_user.id):
            await query.answer(
                "Verified! Now send /start again to use Vampire Music. ✅",
                show_alert=True,
            )
            try:
                await query.message.delete()
            except Exception:
                pass
        else:
            await query.answer(
                "You have not joined the updates channel yet. Join it, then verify again.",
                show_alert=True,
            )
    except ChatAdminRequired:
        LOGGER.exception("Must-join verification requires bot admin in %s", MUST_JOIN_CHANNEL)
        await query.answer("Verification is unavailable. Please contact the bot owner.", show_alert=True)
    except Exception:
        LOGGER.exception("Must-join verification failed for user %s", query.from_user.id)
        await query.answer("Could not verify right now. Please try again.", show_alert=True)
