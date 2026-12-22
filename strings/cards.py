"""Format Telegram HTML cards, retaining only markup supplied by the bot."""
from html import escape

# Pyrogram mentions and translated queue hints already contain trusted HTML.
_TRUSTED = {
    "start_3": {1, 3},
    "start_6": {6},
    "queue_8": {0, 4},
    "admin_6": {0},
}


def render_card(strings, key, *values):
    trusted = _TRUSTED.get(key, ())
    return strings[key].format(*(
        value if index in trusted else escape(str(value))
        for index, value in enumerate(values)
    ))
