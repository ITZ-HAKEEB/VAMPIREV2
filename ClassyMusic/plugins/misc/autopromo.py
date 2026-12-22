import asyncio
import datetime
from ClassyMusic import app
from pyrogram import Client
from ClassyMusic.utils.database import get_served_chats
from config import PROMO, AUTO_GCAST_MSG, AUTO_GCAST
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton




MESSAGE = f"""<blockquote><b>♫ Classy Music</b></blockquote>
<blockquote>Start a voice chat and type /play followed by a song title.
Use /vplay for video or /help for more commands.
@{app.username}</blockquote>"""

BUTTON = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton("➕ Aᴅᴅ ᴍᴇ ʏᴏᴜʀ ɢʀᴏᴜᴘ", url=f"https://t.me/{app.username}?startgroup=s&admin=delete_messages+manage_video_chats+pin_messages+invite_users")
        ]
    ]
)

caption = f"""{AUTO_GCAST_MSG}""" if AUTO_GCAST_MSG else MESSAGE


async def send_message_to_chats():
    try:
        chats = await get_served_chats()

        for chat_info in chats:
            chat_id = chat_info.get('chat_id')
            if isinstance(chat_id, int):  # Check if chat_id is an integer
                try:
                    await app.send_photo(chat_id, photo=PROMO, caption=caption, reply_markup=BUTTON)
                    await asyncio.sleep(5)  # Sleep for 5 second between sending messages
                except Exception as e:
                    pass  # Do nothing if an error occurs while sending message
    except Exception as e:
        pass  # Do nothing if an error occurs while fetching served chats

async def continuous_broadcast():
    while True:
        await send_message_to_chats()

        # Wait for 21600 seconds before next broadcast
        await asyncio.sleep(21600)

# Start the continuous broadcast loop if AUTO_BROADCAST is True
if AUTO_GCAST:  
    asyncio.create_task(continuous_broadcast())
