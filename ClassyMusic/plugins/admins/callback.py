from strings.cards import render_card
import asyncio
import random
from roohifont import fancy

from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from ClassyMusic import YouTube, app
from ClassyMusic.core.call import Classy
from ClassyMusic.misc import SUDOERS, db
from ClassyMusic.utils.database import (
    get_active_chats,
    get_lang,
    get_loop,
    get_upvote_count,
    is_active_chat,
    is_music_playing,
    is_nonadmin_chat,
    music_off,
    music_on,
    set_loop,
)
from ClassyMusic.utils.decorators.language import languageCB
from ClassyMusic.utils.formatters import seconds_to_min
from ClassyMusic.utils.inline import close_markup, stream_markup, stream_markup_timer, speed_markup
from ClassyMusic.utils.inline.play import MORE_OPEN
from ClassyMusic.utils.stream.autoclear import auto_clean
from ClassyMusic.utils.thumbnails import get_thumb
import config
from config import (
    BANNED_USERS,
    SOUNCLOUD_IMG_URL,
    STREAM_IMG_URL,
    TELEGRAM_AUDIO_URL,
    TELEGRAM_VIDEO_URL,
    adminlist,
    confirmer,
    votemode,
)
from strings import get_string

async def _remove_replayed_card(message):
    try:
        await message.delete()
    except Exception:
        pass


checker = {}
upvoters = {}


@app.on_callback_query(filters.regex("ADMIN") & ~BANNED_USERS)
@languageCB
async def del_back_playlist(client, CallbackQuery, _):
    callback_data = CallbackQuery.data.strip()
    callback_request = callback_data.split(None, 1)[1]
    command, chat = callback_request.split("|")
    if "_" in str(chat):
        bet = chat.split("_")
        chat = bet[0]
        counter = bet[1]
    chat_id = int(chat)
    if not await is_active_chat(chat_id):
        return await CallbackQuery.answer(_["general_5"], show_alert=True)
    mention = CallbackQuery.from_user.mention
    if command == "UpVote":
        if chat_id not in votemode:
            votemode[chat_id] = {}
        if chat_id not in upvoters:
            upvoters[chat_id] = {}

        voters = (upvoters[chat_id]).get(CallbackQuery.message.id)
        if not voters:
            upvoters[chat_id][CallbackQuery.message.id] = []

        vote = (votemode[chat_id]).get(CallbackQuery.message.id)
        if not vote:
            votemode[chat_id][CallbackQuery.message.id] = 0

        if CallbackQuery.from_user.id in upvoters[chat_id][CallbackQuery.message.id]:
            (upvoters[chat_id][CallbackQuery.message.id]).remove(
                CallbackQuery.from_user.id
            )
            votemode[chat_id][CallbackQuery.message.id] -= 1
        else:
            (upvoters[chat_id][CallbackQuery.message.id]).append(
                CallbackQuery.from_user.id
            )
            votemode[chat_id][CallbackQuery.message.id] += 1
        upvote = await get_upvote_count(chat_id)
        get_upvotes = int(votemode[chat_id][CallbackQuery.message.id])
        if get_upvotes >= upvote:
            votemode[chat_id][CallbackQuery.message.id] = upvote
            try:
                exists = confirmer[chat_id][CallbackQuery.message.id]
                current = db[chat_id][0]
            except:
                return await CallbackQuery.edit_message_text(f"ғᴀɪʟᴇᴅ.")
            try:
                if current["vidid"] != exists["vidid"]:
                    return await CallbackQuery.edit_message.text(_["admin_35"])
                if current["file"] != exists["file"]:
                    return await CallbackQuery.edit_message.text(_["admin_35"])
            except:
                return await CallbackQuery.edit_message_text(_["admin_36"])
            try:
                await CallbackQuery.edit_message_text(_["admin_37"].format(upvote))
            except:
                pass
            command = counter
            mention = "ᴜᴘᴠᴏᴛᴇs"
        else:
            if (
                CallbackQuery.from_user.id
                in upvoters[chat_id][CallbackQuery.message.id]
            ):
                await CallbackQuery.answer(_["admin_38"], show_alert=True)
            else:
                await CallbackQuery.answer(_["admin_39"], show_alert=True)
            upl = InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton(
                            text=f"👍 {get_upvotes}",
                            callback_data=f"ADMIN  UpVote|{chat_id}_{counter}",
                        )
                    ]
                ]
            )
            await CallbackQuery.answer(_["admin_40"], show_alert=True)
            return await CallbackQuery.edit_message_reply_markup(reply_markup=upl)
    else:
        is_non_admin = await is_nonadmin_chat(CallbackQuery.message.chat.id)
        if not is_non_admin:
            if CallbackQuery.from_user.id not in SUDOERS:
                admins = adminlist.get(CallbackQuery.message.chat.id)
                if not admins:
                    return await CallbackQuery.answer(_["admin_13"], show_alert=True)
                else:
                    if CallbackQuery.from_user.id not in admins:
                        return await CallbackQuery.answer(
                            _["admin_14"], show_alert=True
                        )
    if command in ("More", "Back"):
        key = (CallbackQuery.message.chat.id, CallbackQuery.message.id)
        if command == "More":
            if len(MORE_OPEN) > 2000:
                MORE_OPEN.clear()
            MORE_OPEN.add(key)
        else:
            MORE_OPEN.discard(key)
        await CallbackQuery.answer()
        return await CallbackQuery.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(stream_markup_timer(_, chat_id, more=command == "More"))
        )
    if command in ("SeekBack", "SeekForward"):
        playing = db.get(chat_id)
        if not playing or not playing[0].get("seconds"):
            return await CallbackQuery.answer(fancy("Cannot seek this stream."), show_alert=True)
        item = playing[0]
        path = item.get("speed_path") or item["file"]
        if path.startswith(("vid_", "live_", "index_")):
            return await CallbackQuery.answer(fancy("Cannot seek this stream."), show_alert=True)
        delta = -15 if command == "SeekBack" else 15
        target = max(0, min(int(item.get("seconds", 0)) - 3, int(item.get("played", 0)) + delta))
        try:
            await Classy.seek_stream(chat_id, path, seconds_to_min(target), item["dur"], item["streamtype"])
            if db.get(chat_id) and db[chat_id][0] is item:
                item["played"] = target
            return await CallbackQuery.answer(f"⏱ {seconds_to_min(target)}")
        except Exception:
            return await CallbackQuery.answer(fancy("Seek failed."), show_alert=True)
    if command == "Loop":
        current = await get_loop(chat_id)
        nxt = 5 if not current else (10 if current < 10 else 0)
        await set_loop(chat_id, nxt)
        return await CallbackQuery.answer(fancy(f"Loop: {nxt}" if nxt else "Loop off"), show_alert=True)
    if command == "Shuffle":
        check = db.get(chat_id)
        if not check or len(check) < 3:
            return await CallbackQuery.answer(fancy("Not enough queued tracks."), show_alert=True)
        rest = check[1:]
        random.shuffle(rest)
        check[1:] = rest
        return await CallbackQuery.answer(fancy("Queue shuffled."))
    if command == "Speed":
        await CallbackQuery.answer()
        return await CallbackQuery.message.reply_text(fancy("Playback speed"), reply_markup=speed_markup(_, chat_id))
    if command == "Pause":
        if not await is_music_playing(chat_id):
            return await CallbackQuery.answer(_["admin_1"], show_alert=True)
        await CallbackQuery.answer()
        await music_off(chat_id)
        await Classy.pause_stream(chat_id)
        await CallbackQuery.message.reply_text(
            _["admin_2"].format(mention), reply_markup=close_markup(_)
        )
    elif command == "Resume":
        if await is_music_playing(chat_id):
            return await CallbackQuery.answer(_["admin_3"], show_alert=True)
        await CallbackQuery.answer()
        await music_on(chat_id)
        await Classy.resume_stream(chat_id)
        await CallbackQuery.message.reply_text(
            _["admin_4"].format(mention), reply_markup=close_markup(_)
        )
    elif command == "Stop" or command == "End":
        await CallbackQuery.answer()
        await Classy.stop_stream(chat_id)
        await set_loop(chat_id, 0)
        await app.send_message(
            CallbackQuery.message.chat.id, _["admin_5"].format(mention),
            reply_markup=close_markup(_),
        )
        try:
            await CallbackQuery.message.delete()
        except Exception:
            pass
    elif command == "Skip":
        await CallbackQuery.answer()
        continued = await Classy.advance_stream(chat_id)
        if continued is None:
            return
        try:
            await CallbackQuery.edit_message_reply_markup(reply_markup=close_markup(_))
        except Exception:
            pass
        if not continued:
            await app.send_message(
                CallbackQuery.message.chat.id,
                render_card(_, "admin_6", mention, CallbackQuery.message.chat.title),
                reply_markup=close_markup(_),
            )
    elif command == "Replay":
        check = db.get(chat_id)
        if not check:
            return await CallbackQuery.answer(_["queue_2"], show_alert=True)
        txt = f"➻ sᴛʀᴇᴀᴍ ʀᴇ-ᴘʟᴀʏᴇᴅ 🎄\n│ \n└ʙʏ : {mention} 🥀"
        await CallbackQuery.answer()
        queued = check[0]["file"]
        title = (check[0]["title"]).title()
        user = check[0]["by"]
        duration = check[0]["dur"]
        streamtype = check[0]["streamtype"]
        videoid = check[0]["vidid"]
        status = True if str(streamtype) == "video" else None
        db[chat_id][0]["played"] = 0
        exis = (check[0]).get("old_dur")
        if exis:
            db[chat_id][0]["dur"] = exis
            db[chat_id][0]["seconds"] = check[0]["old_second"]
            db[chat_id][0]["speed_path"] = None
            db[chat_id][0]["speed"] = 1.0
        if "live_" in queued:
            n, link = await YouTube.video(videoid, True)
            if n == 0:
                return await CallbackQuery.message.reply_text(
                    text=_["admin_7"].format(title),
                    reply_markup=close_markup(_),
                )
            try:
                image = await YouTube.thumbnail(videoid, True)
            except:
                image = None
            try:
                await Classy.skip_stream(chat_id, link, video=status, image=image)
            except:
                return await CallbackQuery.message.reply_text(_["call_6"])
            button = stream_markup(_, chat_id)
            img = await get_thumb(videoid, title=title, duration=duration)
            run = await CallbackQuery.message.reply_photo(
                photo=img,
                caption=render_card(_, "stream_1",
                    f"https://t.me/{app.username}?start=info_{videoid}",
                    title[:23],
                    duration,
                    user,
                video=bool(status)),
                reply_markup=InlineKeyboardMarkup(button),
            )
            db[chat_id][0]["mystic"] = run
            db[chat_id][0]["markup"] = "tg"
            await _remove_replayed_card(CallbackQuery.message)
        elif "vid_" in queued:
            mystic = await CallbackQuery.message.reply_text(
                _["call_7"], disable_web_page_preview=True
            )
            try:
                file_path, direct = await YouTube.download(
                    videoid,
                    mystic,
                    videoid=True,
                    video=status,
                )
            except:
                return await mystic.edit_text(_["call_6"])
            try:
                image = await YouTube.thumbnail(videoid, True)
            except:
                image = None
            try:
                await Classy.skip_stream(chat_id, file_path, video=status, image=image)
            except:
                return await mystic.edit_text(_["call_6"])
            button = stream_markup(_, chat_id)
            img = await get_thumb(videoid, title=title, duration=duration)
            run = await CallbackQuery.message.reply_photo(
                photo=img,
                caption=render_card(_, "stream_1",
                    f"https://t.me/{app.username}?start=info_{videoid}",
                    title[:23],
                    duration,
                    user,
                video=bool(status)),
                reply_markup=InlineKeyboardMarkup(button),
            )
            db[chat_id][0]["mystic"] = run
            db[chat_id][0]["markup"] = "stream"
            await _remove_replayed_card(CallbackQuery.message)
            await mystic.delete()
        elif "index_" in queued:
            try:
                await Classy.skip_stream(chat_id, videoid, video=status)
            except:
                return await CallbackQuery.message.reply_text(_["call_6"])
            button = stream_markup(_, chat_id)
            run = await CallbackQuery.message.reply_photo(
                photo=STREAM_IMG_URL,
                caption=render_card(_, "stream_2", user, video=bool(status)),
                reply_markup=InlineKeyboardMarkup(button),
            )
            db[chat_id][0]["mystic"] = run
            db[chat_id][0]["markup"] = "tg"
            await _remove_replayed_card(CallbackQuery.message)
        else:
            if videoid == "telegram":
                image = None
            elif videoid == "soundcloud":
                image = None
            else:
                try:
                    image = await YouTube.thumbnail(videoid, True)
                except:
                    image = None
            try:
                await Classy.skip_stream(chat_id, queued, video=status, image=image)
            except:
                return await CallbackQuery.message.reply_text(_["call_6"])
            if videoid == "telegram":
                button = stream_markup(_, chat_id)
                run = await CallbackQuery.message.reply_photo(
                    photo=TELEGRAM_AUDIO_URL
                    if str(streamtype) == "audio"
                    else TELEGRAM_VIDEO_URL,
                    caption=render_card(_, "stream_1",
                        config.SUPPORT_CHAT, title[:23], duration, user,
                    video=bool(status)),
                    reply_markup=InlineKeyboardMarkup(button),
                )
                db[chat_id][0]["mystic"] = run
                db[chat_id][0]["markup"] = "tg"
            elif videoid == "soundcloud":
                button = stream_markup(_, chat_id)
                run = await CallbackQuery.message.reply_photo(
                    photo=SOUNCLOUD_IMG_URL
                    if str(streamtype) == "audio"
                    else TELEGRAM_VIDEO_URL,
                    caption=render_card(_, "stream_1",
                        config.SUPPORT_CHAT, title[:23], duration, user,
                    video=bool(status)),
                    reply_markup=InlineKeyboardMarkup(button),
                )
                db[chat_id][0]["mystic"] = run
                db[chat_id][0]["markup"] = "tg"
            else:
                button = stream_markup(_, chat_id)
                img = await get_thumb(videoid, title=title, duration=duration)
                run = await CallbackQuery.message.reply_photo(
                    photo=img,
                    caption=render_card(_, "stream_1",
                        f"https://t.me/{app.username}?start=info_{videoid}",
                        title[:23],
                        duration,
                        user,
                    video=bool(status)),
                    reply_markup=InlineKeyboardMarkup(button),
                )
                db[chat_id][0]["mystic"] = run
                db[chat_id][0]["markup"] = "stream"
            await _remove_replayed_card(CallbackQuery.message)


async def markup_timer():
    while not await asyncio.sleep(7):
        active_chats = await get_active_chats()
        for chat_id in active_chats:
            try:
                if not await is_music_playing(chat_id):
                    continue
                playing = db.get(chat_id)
                if not playing:
                    continue
                item = playing[0]
                duration_seconds = int(item["seconds"])
                if duration_seconds == 0:
                    continue
                try:
                    mystic = item["mystic"]
                except:
                    continue
                try:
                    check = checker[chat_id][mystic.id]
                    if check is False:
                        continue
                except:
                    pass
                try:
                    language = await get_lang(chat_id)
                    _ = get_string(language)
                except:
                    _ = get_string("en")
                try:
                    buttons = stream_markup_timer(
                        _,
                        chat_id,
                        seconds_to_min(item["played"]),
                        item["dur"],
                        more=(mystic.chat.id, mystic.id) in MORE_OPEN,
                    )
                    if not db.get(chat_id) or db[chat_id][0] is not item:
                        continue
                    await mystic.edit_reply_markup(
                        reply_markup=InlineKeyboardMarkup(buttons)
                    )
                except:
                    continue
            except:
                continue


asyncio.create_task(markup_timer())
