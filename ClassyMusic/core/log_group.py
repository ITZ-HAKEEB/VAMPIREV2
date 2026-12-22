"""Log delivery is independent of playback and voice chat membership."""
import asyncio
import logging

import config

log = logging.getLogger(__name__)


async def send_log(client, text, **kwargs):
    if config.LOGGER_ID >= 0:
        log.warning("Set LOGGER_ID to the negative ID of a private log group.")
        return False
    try:
        await asyncio.wait_for(
            client.send_message(
                chat_id=config.LOGGER_ID, text=text,
                disable_web_page_preview=True, **kwargs
            ),
            timeout=8,
        )
    except Exception as exc:
        log.warning(
            "Log delivery failed (%s). Check LOGGER_ID and the bot's send permission.",
            type(exc).__name__,
        )
        return False
    return True
