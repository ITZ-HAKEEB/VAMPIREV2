from pyrogram import filters
from pyrogram.enums import ChatMemberStatus
from pyrogram.errors import MessageNotModified
from pyrogram.types import CallbackQuery, InlineKeyboardMarkup, Message
from VampireMusic.utils.ui import button as InlineKeyboardButton
from strings.cards import fancy

from VampireMusic import app
from VampireMusic.utils.database import autoplay_off, autoplay_on, is_autoplay_on
from VampireMusic.utils.decorators import AdminRightsCheck
from config import BANNED_USERS

PHOTO_URL = "https://files.catbox.moe/6r97s4.jpg"


def get_panel(chat_id: int, enabled: bool):
    status = fancy("🟢 Enabled" if enabled else "🔴 Disabled")
    caption = fancy(
        "<b>🎵 Auto Play Settings</b>\n\n"
        "➻ Manage Auto Play feature for this group.\n\n"
        f"<b>✦ Current Status</b>\n{status}\n\n"
        "━━━━━━━━━━━━━━━\n⚡ Powered by BetaBots"
    )
    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("Enable", callback_data=f"AUTOPLAY_ENABLE|{chat_id}"),
                InlineKeyboardButton("Disable", callback_data=f"AUTOPLAY_DISABLE|{chat_id}"),
            ],
            [InlineKeyboardButton(f"Auto Play: {status}", callback_data="AUTOPLAY_STATUS")],
        ]
    )
    return caption, buttons


async def _send_panel(message, caption, buttons):
    try:
        return await message.reply_photo(PHOTO_URL, caption=caption, reply_markup=buttons)
    except Exception:
        return await message.reply_text(caption, reply_markup=buttons)


async def _edit_panel(message, caption, buttons):
    if getattr(message, "photo", None):
        return await message.edit_caption(caption=caption, reply_markup=buttons)
    return await message.edit_text(caption, reply_markup=buttons)


@app.on_message(filters.command(["autoplay"]) & filters.group & ~BANNED_USERS)
@AdminRightsCheck
async def autoplay_mode(client, message: Message, _, chat_id):
    if len(message.command) > 1:
        query = message.command[1].lower()
        if query in ["enable", "on"]:
            await autoplay_on(chat_id)
            caption, buttons = get_panel(chat_id, True)
            return await _send_panel(message, caption + "\n\n" + fancy("✅ Autoplay enabled!"), buttons)
        if query in ["disable", "off"]:
            await autoplay_off(chat_id)
            caption, buttons = get_panel(chat_id, False)
            return await _send_panel(message, caption + "\n\n" + fancy("❌ Autoplay disabled!"), buttons)

    enabled = await is_autoplay_on(chat_id)
    caption, buttons = get_panel(chat_id, enabled)
    await _send_panel(message, caption, buttons)


async def _is_admin(query: CallbackQuery, chat_id: int) -> bool:
    member = await app.get_chat_member(chat_id, query.from_user.id)
    return member.status in [ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER]


@app.on_callback_query(filters.regex("^AUTOPLAY_ENABLE") & ~BANNED_USERS)
async def autoplay_enable(_, query: CallbackQuery):
    chat_id = int(query.data.split("|")[1])
    if not await _is_admin(query, chat_id):
        return await query.answer("❌ You must be an admin to change this setting!", show_alert=True)
    await autoplay_on(chat_id)
    caption, buttons = get_panel(chat_id, True)
    try:
        await _edit_panel(query.message, caption, buttons)
    except MessageNotModified:
        pass
    await query.answer("Autoplay enabled ✅")


@app.on_callback_query(filters.regex("^AUTOPLAY_DISABLE") & ~BANNED_USERS)
async def autoplay_disable(_, query: CallbackQuery):
    chat_id = int(query.data.split("|")[1])
    if not await _is_admin(query, chat_id):
        return await query.answer("❌ You must be an admin to change this setting!", show_alert=True)
    await autoplay_off(chat_id)
    caption, buttons = get_panel(chat_id, False)
    try:
        await query.message.edit_text(caption, reply_markup=buttons)
    except MessageNotModified:
        pass
    await query.answer("Autoplay disabled ❌")


@app.on_callback_query(filters.regex("^AUTOPLAY_TOGGLE") & ~BANNED_USERS)
async def autoplay_toggle(_, query: CallbackQuery):
    """Button on the now-playing card: flips autoplay and refreshes the card keyboard."""
    chat_id = int(query.data.split("|")[1])
    if not await _is_admin(query, chat_id):
        return await query.answer("❌ Only admins can change this.", show_alert=True)
    if await is_autoplay_on(chat_id):
        await autoplay_off(chat_id)
        await query.answer("Autoplay disabled ❌")
    else:
        await autoplay_on(chat_id)
        await query.answer("Autoplay enabled ✅")
    try:
        await query.message.edit_reply_markup(
            reply_markup=InlineKeyboardMarkup(_rebuild_rows(query, chat_id))
        )
    except Exception:
        pass


def _rebuild_rows(query: CallbackQuery, chat_id: int):
    """Keep the existing rows; only swap the autoplay button label."""
    from VampireMusic.utils.database import autoplay as _cache
    on = bool(_cache.get(int(chat_id)))
    rows = []
    for row in query.message.reply_markup.inline_keyboard:
        new_row = []
        for btn in row:
            if (btn.callback_data or "").startswith("AUTOPLAY_TOGGLE"):
                new_row.append(InlineKeyboardButton(
                    f"♫ Autoplay: {'ON ✅' if on else 'OFF ❌'}",
                    callback_data=btn.callback_data,
                ))
            else:
                new_row.append(btn)
        rows.append(new_row)
    return rows


@app.on_callback_query(filters.regex("^AUTOPLAY_STATUS$") & ~BANNED_USERS)
async def autoplay_status(_, query: CallbackQuery):
    await query.answer(fancy("Auto Play Status Panel"))
