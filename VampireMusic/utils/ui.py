"""VampireMusic's styled text, without random colors or premium-only buttons."""
from pyrogram.types import InlineKeyboardButton
from strings.cards import fancy


def button(text, *args, **kwargs):
    return InlineKeyboardButton(fancy(text), *args, **kwargs)
