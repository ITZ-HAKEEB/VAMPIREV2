"""Central Telegram inline-button styling for VampireMusic.

Uses Bot API button colors and a Premium custom-emoji icon when supported.
All callback data, URLs and other button actions are preserved unchanged.
"""
import re\n\nfrom pyrogram.types import InlineKeyboardButton

from strings.cards import fancy

# A Telegram custom emoji ID already used by this project.
# Telegram only displays button icons when the bot/account and chat context
# meet Telegram's Premium custom-emoji requirements.
BUTTON_EMOJI_ID = 5895512435384651275


def _button_style(text, callback_data=None, explicit=None):
    """Choose a Telegram-supported button color from its purpose."""
    if explicit:
        return explicit

    label = str(text or "").casefold()
    action = str(callback_data or "").casefold()
    value = f"{label} {action}"

    danger_words = (
        "close", "cancel", "stop", "delete", "remove", "reject",
        "ban", "block", "forceclose", "leave",
    )
    success_words = (
        "play", "resume", "start", "join", "confirm", "enable",
        "approve", "add", "on", "success",
    )

    if any(re.search(rf"(?<![a-z]){re.escape(word)}(?![a-z])", value) for word in danger_words):
        return "danger"
    if any(re.search(rf"(?<![a-z]){re.escape(word)}(?![a-z])", value) for word in success_words):
        return "success"
    return "primary"


def button(text, *args, **kwargs):
    """Create a consistently styled Telegram inline button."""
    explicit_style = kwargs.pop("style", None)
    custom_emoji = kwargs.pop("icon_custom_emoji_id", BUTTON_EMOJI_ID)

    kwargs["style"] = _button_style(
        text,
        callback_data=kwargs.get("callback_data"),
        explicit=explicit_style,
    )
    if custom_emoji:
        kwargs["icon_custom_emoji_id"] = custom_emoji

    return InlineKeyboardButton(fancy(text), *args, **kwargs)
