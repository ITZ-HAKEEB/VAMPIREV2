from strings.cards import render_card
from strings.cards import fancy
from pyrogram import filters
from pyrogram.types import Message

from VampireMusic import app
from VampireMusic.core.call import Classy
from VampireMusic.misc import db
from VampireMusic.utils.database import get_loop
from VampireMusic.utils.decorators import AdminRightsCheck
from VampireMusic.utils.inline import close_markup
from config import BANNED_USERS


@app.on_message(
    filters.command(["skip", "cskip", "next", "cnext"]) & filters.group & ~BANNED_USERS
)
@AdminRightsCheck
async def skip(cli, message: Message, _, chat_id):
    check = db.get(chat_id)
    if not check:
        return await message.reply_text(_["queue_2"])
    count = 1
    if len(message.command) > 1:
        if await get_loop(chat_id):
            return await message.reply_text(_["admin_8"])
        state = message.command[1]
        if not state.isnumeric():
            return await message.reply_text(_["admin_9"])
        count = int(state)
        if not 1 <= count <= len(check) - 1:
            return await message.reply_text(_["admin_11"].format(max(0, len(check) - 1)))
    user = message.from_user.mention if message.from_user else message.chat.title
    continued = await Classy.advance_stream(chat_id, count)
    if continued is None:
        return await message.reply_text("Changing track, please wait.")
    if continued:
        return await message.reply_text(f"♫ {fancy('Track skipped by')} {user}", reply_markup=close_markup(_))
    return await message.reply_text(
        render_card(_, "admin_6", user, message.chat.title),
        reply_markup=close_markup(_),
    )
