from VampireMusic.utils.ui import button as InlineKeyboardButton
from strings.cards import fancy, start_caption

import config
from VampireMusic import app


def start_panel(_):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["S_B_1"], url=f"https://t.me/{app.username}?startgroup=true"
            ),
            InlineKeyboardButton(text="Chat Group", url=config.CHAT_GROUP),
        ],
    ]
    return buttons


def private_panel(_):
    return [
        [InlineKeyboardButton("✧₊ Add me to your chat ₊✧", url=f"https://t.me/{app.username}?startgroup=true")],
        [InlineKeyboardButton("Help & Commands", callback_data="settings_back_helper")],
        [InlineKeyboardButton("Updates", url=config.SUPPORT_CHANNEL),
         InlineKeyboardButton("Support", url=config.SUPPORT_CHAT)],
        [InlineKeyboardButton(text=_["S_B_6"], url=config.HELP_CONTACT)],
    ]


def private_caption(strings, user, bot):
    import time

    import psutil

    from VampireMusic.misc import _boot_
    from VampireMusic.utils.formatters import get_readable_time

    uptime = get_readable_time(max(0, int(time.time() - _boot_))) or "0s"
    return start_caption(user, bot) + (
        f"\n\n<b>{fancy('Uptime')}:</b> {uptime}\n"
        f"<b>{fancy('Storage')}:</b> {psutil.disk_usage('/').percent}%\n"
        f"<b>{fancy('CPU')}:</b> {psutil.cpu_percent()}%\n"
        f"<b>{fancy('RAM')}:</b> {psutil.virtual_memory().percent}%"
    )
