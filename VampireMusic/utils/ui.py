"""Central inline-button helper compatible with the installed Pyrogram version."""
from pyrogram.types import InlineKeyboardButton

from strings.cards import fancy


def button(text, *args, **kwargs):
    """Create an inline button while safely ignoring unsupported visual options.

    Pyrogram's InlineKeyboardButton does not accept Bot API style/icon options.
    Keep all supported action arguments (url, callback_data, etc.) unchanged.
    """
    kwargs.pop("style", None)
    kwargs.pop("icon_custom_emoji_id", None)
    return InlineKeyboardButton(fancy(text), *args, **kwargs)
