"""Format Telegram HTML cards, retaining only markup supplied by the bot."""
from html import escape
from roohifont import fancy, nice_duration, player_caption, stream_type_label

# Pyrogram mentions and translated queue hints already contain trusted HTML.
_TRUSTED = {
    "start_3": {1, 3},
    "start_6": {6},
    "queue_8": {0, 4},
    "admin_6": {0},
}


def render_card(strings, key, *values, video=False):
    if key == "stream_1" and len(values) >= 4:
        return player_caption(*values[:4], video=video)
    if key == "stream_2" and values:
        return (
            f"<b>🔴 {fancy('Live stream activated.')} | {fancy('Enjoy the music')} |</b>\n\n"
            f"▫️ <b>{fancy('Stream Type')} :</b> {stream_type_label(video)}\n"
            f"▫️ <b>{fancy('Requested by')} :</b> {escape(str(values[0]))}"
        )
    if key == "queue_4" and len(values) >= 4:
        pos, title, dur, user = values[:4]
        return (
            f"<b>✚ {fancy('Added to queue at')} #{escape(str(pos))}</b>\n\n"
            f"▫️ <b>{fancy('Melody')} :</b> {escape(str(title))}\n"
            f"▫️ <b>{fancy('Length')} :</b> {nice_duration(dur)}\n"
            f"▫️ <b>{fancy('Requested by')} :</b> {escape(str(user))}"
        )
    trusted = _TRUSTED.get(key, ())
    return strings[key].format(*(
        value if index in trusted else escape(str(value))
        for index, value in enumerate(values)
    ))
