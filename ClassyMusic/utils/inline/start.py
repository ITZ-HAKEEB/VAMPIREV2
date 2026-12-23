from pyrogram.types import InlineKeyboardButton

import config
from ClassyMusic import app


def start_panel(_):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["S_B_1"], url=f"https://t.me/{app.username}?startgroup=true"
            ),
            InlineKeyboardButton(text="Cʜᴀᴛ Gʀᴏᴜᴘ", url=config.CHAT_GROUP),
        ],
    ]
    return buttons


def private_panel(_):
    buttons = [
        [
            InlineKeyboardButton(
                text=_["S_B_3"],
                url=f"https://t.me/{app.username}?startgroup=true",
            )
        ],
        [InlineKeyboardButton(text=_["S_B_4"], callback_data="settings_back_helper")],
        [
            InlineKeyboardButton(text="Sᴜᴘᴘᴏʀᴛ", url=config.SUPPORT_CHAT),
            InlineKeyboardButton(text=_["S_B_2"], url=config.SUPPORT_CHAT),
        ],
        [
            InlineKeyboardButton(text="Uᴘᴅᴀᴛᴇs", url=config.SUPPORT_CHANNEL),
        ],
    ]
    return buttons


def private_caption(strings, user, bot):
    import time

    import psutil

    from ClassyMusic.misc import _boot_
    from ClassyMusic.utils.formatters import get_readable_time

    uptime = get_readable_time(max(0, int(time.time() - _boot_))) or "0s"
    return strings["start_2"].format(
        user, bot, uptime, f"{psutil.disk_usage('/').percent}%",
        f"{psutil.cpu_percent()}%", f"{psutil.virtual_memory().percent}%",
    )
