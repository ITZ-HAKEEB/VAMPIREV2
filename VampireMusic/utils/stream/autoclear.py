import os

from config import autoclean


async def delete_player_card(item):
    """Remove only the bot's stored now-playing message for this queue item."""
    if not isinstance(item, dict):
        return
    card = item.pop("mystic", None)
    if card is None:
        return
    try:
        await card.delete()
    except Exception:
        pass


async def auto_clean(popped):
    await delete_player_card(popped)
    try:
        rem = popped["file"]
        autoclean.remove(rem)
        count = autoclean.count(rem)
        if count == 0:
            if isinstance(rem, str) and not rem.startswith(("vid_", "live_", "index_")):
                try:
                    os.remove(rem)
                except:
                    pass
    except:
        pass
