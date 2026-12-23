"""ClassyMusic's Roohi-style text, without random colors or premium-only buttons."""
from pyrogram.types import InlineKeyboardButton
from roohifont import fancy


def button(text, *args, **kwargs):
    return InlineKeyboardButton(fancy(text), *args, **kwargs)
