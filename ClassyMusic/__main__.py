import asyncio
import importlib

from pyrogram import idle
from pytgcalls.exceptions import NoActiveGroupCall

import config
from ClassyMusic import LOGGER, app, userbot
from ClassyMusic.core.call import Classy
from ClassyMusic.misc import sudo
from ClassyMusic.plugins import ALL_MODULES
from ClassyMusic.utils.database import get_banned_users, get_gbanned, load_autoplay_cache
from config import BANNED_USERS


async def init():
    if (
        not config.STRING1
        and not config.STRING2
        and not config.STRING3
        and not config.STRING4
        and not config.STRING5
    ):
        LOGGER(__name__).error("Assistant client variables not defined, exiting...")
        exit()
    await sudo()
    await load_autoplay_cache()   # autoplay buttons must show the right state after restart
    try:
        users = await get_gbanned()
        for user_id in users:
            BANNED_USERS.add(user_id)
        users = await get_banned_users()
        for user_id in users:
            BANNED_USERS.add(user_id)
    except:
        pass
    await app.start()
    for all_module in ALL_MODULES:
        importlib.import_module("ClassyMusic.plugins" + all_module)
    LOGGER("ClassyMusic.plugins").info("Successfully Imported Modules...")
    await userbot.start()
    await Classy.start()
    try:
        await Classy.stream_call("https://te.legra.ph/file/29f784eb49d230ab62e9e.mp4")
    except NoActiveGroupCall:
        LOGGER("ClassyMusic").error(
            "Please turn on the videochat of your log group/channel.\n\nStopping Bot..."
        )
        exit()
    except:
        pass
    await Classy.decorators()
    LOGGER("ClassyMusic").info(
        "Classy Music started successfully."
    )
    await idle()
    await app.stop()
    await userbot.stop()
    LOGGER("ClassyMusic").info("Stopping Classy Music Bot...")


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(init())
