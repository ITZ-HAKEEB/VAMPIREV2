from strings.cards import render_card
from strings.cards import fancy
import asyncio
import os
from datetime import datetime, timedelta
from typing import Union

from pyrogram import Client
from pyrogram.types import InlineKeyboardMarkup
from pytgcalls import PyTgCalls
from pytgcalls.exceptions import NoActiveGroupCall
from pytgcalls.types import AudioQuality, MediaStream, VideoQuality

import config
from VampireMusic import LOGGER, YouTube, app
from VampireMusic.misc import db
from VampireMusic.utils.autoplay import fetch_autoplay_track, note_played, remember_played
from VampireMusic.utils.database import (
    add_active_chat,
    is_autoplay_on,
    is_active_chat,
    add_active_video_chat,
    get_lang,
    get_loop,
    group_assistant,
    is_autoend,
    music_on,
    remove_active_chat,
    remove_active_video_chat,
    set_loop,
)
from VampireMusic.utils.exceptions import AssistantErr
from VampireMusic.utils.formatters import check_duration, seconds_to_min, speed_converter
from VampireMusic.utils.inline.play import stream_markup
from VampireMusic.utils.logger import autoplay_logs
from VampireMusic.utils.stream.autoclear import auto_clean, delete_player_card
from VampireMusic.utils.stream.queue import put_queue
from VampireMusic.utils.thumbnails import get_thumb
from strings import get_string

autoend = {}
counter = {}
_transition_locks = {}


async def _clear_(chat_id):
    old_queue = db.get(chat_id) or []
    db[chat_id] = []
    for item in old_queue:
        await delete_player_card(item)
    await remove_active_video_chat(chat_id)
    await remove_active_chat(chat_id)


class Call:
    def __init__(self):
        self.userbot1 = Client(
            name="ClassyAss1",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            session_string=str(config.STRING1),
        )
        self.one = PyTgCalls(
            self.userbot1,
            cache_duration=100,
        )
        self.userbot2 = Client(
            name="ClassyAss2",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            session_string=str(config.STRING2),
        )
        self.two = PyTgCalls(
            self.userbot2,
            cache_duration=100,
        )
        self.userbot3 = Client(
            name="ClassyAss3",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            session_string=str(config.STRING3),
        )
        self.three = PyTgCalls(
            self.userbot3,
            cache_duration=100,
        )
        self.userbot4 = Client(
            name="ClassyAss4",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            session_string=str(config.STRING4),
        )
        self.four = PyTgCalls(
            self.userbot4,
            cache_duration=100,
        )
        self.userbot5 = Client(
            name="ClassyAss5",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            session_string=str(config.STRING5),
        )
        self.five = PyTgCalls(
            self.userbot5,
            cache_duration=100,
        )

    async def pause_stream(self, chat_id: int):
        assistant = await group_assistant(self, chat_id)
        await assistant.pause(chat_id)

    async def resume_stream(self, chat_id: int):
        assistant = await group_assistant(self, chat_id)
        await assistant.resume(chat_id)

    async def stop_stream(self, chat_id: int):
        assistant = await group_assistant(self, chat_id)
        try:
            await _clear_(chat_id)
            await assistant.leave_call(chat_id)
        except:
            pass

    async def stop_stream_force(self, chat_id: int):
        try:
            if config.STRING1:
                await self.one.leave_call(chat_id)
        except:
            pass
        try:
            if config.STRING2:
                await self.two.leave_call(chat_id)
        except:
            pass
        try:
            if config.STRING3:
                await self.three.leave_call(chat_id)
        except:
            pass
        try:
            if config.STRING4:
                await self.four.leave_call(chat_id)
        except:
            pass
        try:
            if config.STRING5:
                await self.five.leave_call(chat_id)
        except:
            pass
        try:
            await _clear_(chat_id)
        except:
            pass

    async def speedup_stream(self, chat_id: int, file_path, speed, playing):
        assistant = await group_assistant(self, chat_id)
        if str(speed) != str("1.0"):
            base = os.path.basename(file_path)
            chatdir = os.path.join(os.getcwd(), "playback", str(speed))
            if not os.path.isdir(chatdir):
                os.makedirs(chatdir)
            out = os.path.join(chatdir, base)
            if not os.path.isfile(out):
                if str(speed) == str("0.5"):
                    vs = 2.0
                if str(speed) == str("0.75"):
                    vs = 1.35
                if str(speed) == str("1.5"):
                    vs = 0.68
                if str(speed) == str("2.0"):
                    vs = 0.5
                proc = await asyncio.create_subprocess_shell(
                    cmd=(
                        "ffmpeg "
                        "-i "
                        f"{file_path} "
                        "-filter:v "
                        f"setpts={vs}*PTS "
                        "-filter:a "
                        f"atempo={speed} "
                        f"{out}"
                    ),
                    stdin=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE,
                )
                await proc.communicate()
            else:
                pass
        else:
            out = file_path
        dur = await asyncio.get_event_loop().run_in_executor(None, check_duration, out)
        dur = int(dur)
        played, con_seconds = speed_converter(playing[0]["played"], speed)
        duration = seconds_to_min(dur)
        stream = (
            MediaStream(
                out,
                audio_parameters=AudioQuality.HIGH,
                video_parameters=VideoQuality.SD_480p,
                ffmpeg_parameters=f"-ss {played} -to {duration}",
            )
            if playing[0]["streamtype"] == "video"
            else MediaStream(
                out,
                audio_parameters=AudioQuality.HIGH,
                ffmpeg_parameters=f"-ss {played} -to {duration}",
            )
        )
        if str(db[chat_id][0]["file"]) == str(file_path):
            await assistant.play(chat_id, stream)
        else:
            raise AssistantErr("Umm")
        if str(db[chat_id][0]["file"]) == str(file_path):
            exis = (playing[0]).get("old_dur")
            if not exis:
                db[chat_id][0]["old_dur"] = db[chat_id][0]["dur"]
                db[chat_id][0]["old_second"] = db[chat_id][0]["seconds"]
            db[chat_id][0]["played"] = con_seconds
            db[chat_id][0]["dur"] = duration
            db[chat_id][0]["seconds"] = dur
            db[chat_id][0]["speed_path"] = out
            db[chat_id][0]["speed"] = speed

    async def force_stop_stream(self, chat_id: int):
        assistant = await group_assistant(self, chat_id)
        try:
            check = db.get(chat_id)
            popped = check.pop(0)
            await auto_clean(popped)
        except:
            pass
        await remove_active_video_chat(chat_id)
        await remove_active_chat(chat_id)
        try:
            await assistant.leave_call(chat_id)
        except:
            pass

    async def skip_stream(
        self,
        chat_id: int,
        link: str,
        video: Union[bool, str] = None,
        image: Union[bool, str] = None,
    ):
        assistant = await group_assistant(self, chat_id)
        if video:
            stream = MediaStream(
                link,
                audio_parameters=AudioQuality.HIGH,
                video_parameters=VideoQuality.SD_480p,
            )
        else:
            stream = MediaStream(link, audio_parameters=AudioQuality.HIGH)
        await assistant.play(
            chat_id,
            stream,
        )

    async def seek_stream(self, chat_id, file_path, to_seek, duration, mode):
        assistant = await group_assistant(self, chat_id)
        stream = (
            MediaStream(
                file_path,
                audio_parameters=AudioQuality.HIGH,
                video_parameters=VideoQuality.SD_480p,
                ffmpeg_parameters=f"-ss {to_seek} -to {duration}",
            )
            if mode == "video"
            else MediaStream(
                file_path,
                audio_parameters=AudioQuality.HIGH,
                ffmpeg_parameters=f"-ss {to_seek} -to {duration}",
            )
        )
        await assistant.play(chat_id, stream)

    async def join_call(
        self,
        chat_id: int,
        original_chat_id: int,
        link,
        video: Union[bool, str] = None,
        image: Union[bool, str] = None,
    ):
        assistant = await group_assistant(self, chat_id)
        language = await get_lang(chat_id)
        _ = get_string(language)
        if video:
            stream = MediaStream(
                link,
                audio_parameters=AudioQuality.HIGH,
                video_parameters=VideoQuality.SD_480p,
            )
        else:
            stream = (
                MediaStream(
                    link,
                    audio_parameters=AudioQuality.HIGH,
                    video_parameters=VideoQuality.SD_480p,
                )
                if video
                else MediaStream(link, audio_parameters=AudioQuality.HIGH)
            )
        try:
            await assistant.play(
                chat_id,
                stream,
            )
        except NoActiveGroupCall:
            raise AssistantErr(_["call_8"])
        except Exception as e:
            if "already" in str(e).lower():
                raise AssistantErr(_["call_9"])
            raise AssistantErr(_["call_10"])
        await add_active_chat(chat_id)
        await music_on(chat_id)
        if video:
            await add_active_video_chat(chat_id)
        if await is_autoend():
            counter[chat_id] = {}
            users = len(await assistant.get_participants(chat_id))
            if users == 1:
                autoend[chat_id] = datetime.now() + timedelta(minutes=1)

    async def _show_now_playing(self, chat_id, item):
        """Use the same interactive player for queued and autoplay tracks."""
        original = item["chat_id"]
        try:
            language = get_string(await get_lang(original))
        except Exception:
            language = get_string("en")
        vidid = item["vidid"]
        title = item["title"]
        user = item["by"]
        link = config.SUPPORT_CHAT
        photo = config.STREAM_IMG_URL
        if vidid == "telegram":
            photo = config.TELEGRAM_VIDEO_URL if item["streamtype"] == "video" else config.TELEGRAM_AUDIO_URL
        elif vidid == "soundcloud":
            photo = config.SOUNCLOUD_IMG_URL
        elif not item["file"].startswith("index_"):
            link = f"https://t.me/{app.username}?start=info_{vidid}"
            try:
                photo = await asyncio.wait_for(get_thumb(vidid, title=title, duration=item.get("dur"), thumbnail=item.get("thumbnail"), played_by=user), timeout=18)
            except Exception:
                pass
        if not db.get(chat_id) or db[chat_id][0] is not item:
            return
        caption = (
            render_card(language, "stream_2", user, video=item["streamtype"] == "video")
            if item["file"].startswith("index_")
            else render_card(language, "stream_1", link, title[:60], item["dur"], user, video=item["streamtype"] == "video")
        )
        markup = InlineKeyboardMarkup(stream_markup(language, chat_id))
        try:
            run = await app.send_photo(original, photo=photo, caption=caption, reply_markup=markup, has_spoiler=True)
        except Exception:
            try:
                run = await app.send_message(original, caption, reply_markup=markup, disable_web_page_preview=True)
            except Exception as exc:
                LOGGER(__name__).warning(f"Player notification failed: {exc}")
                return
        if not db.get(chat_id) or db[chat_id][0] is not item:
            try:
                await run.delete()
            except Exception:
                pass
            return
        await delete_player_card(item)
        item["mystic"] = run
        item["markup"] = "stream"

    async def _set_playing_state(self, chat_id, video):
        await music_on(chat_id)
        if video:
            await add_active_video_chat(chat_id)
        else:
            await remove_active_video_chat(chat_id)

    async def _log_autoplay(self, chat_id, title, duration):
        """Send the existing autoplay log without interrupting playback."""
        try:
            await asyncio.wait_for(
                autoplay_logs(chat_id, title, duration), timeout=20
            )
        except Exception as exc:
            LOGGER(__name__).warning(f"Autoplay log failed in {chat_id}: {exc}")

    async def autoplay_start(self, chat_id, original_chat_id, seed_title, seed_vidid=None, client=None) -> bool:
        """Try related, unplayed songs; leave queued user requests ahead of autoplay."""
        queue = db.get(chat_id)
        assistant = client or await group_assistant(self, chat_id)
        if seed_vidid:
            remember_played(chat_id, seed_vidid)
        for _attempt in range(5):
            if db.get(chat_id) is not queue or queue or not await is_active_chat(chat_id):
                return False
            if not await is_autoplay_on(chat_id):
                return False
            try:
                candidate = await fetch_autoplay_track(chat_id, seed_title, seed_vidid)
                if not candidate:
                    break
                vidid = candidate["vidid"]
                remember_played(chat_id, vidid)
                file_path, _ = await YouTube.download(
                    vidid, None, videoid=True, title=candidate.get("title")
                )
                if not file_path:
                    continue
                if db.get(chat_id) is not queue or queue or not await is_active_chat(chat_id):
                    return False
                if not await is_autoplay_on(chat_id):
                    return False
                await assistant.play(chat_id, MediaStream(file_path, audio_parameters=AudioQuality.HIGH))
                if db.get(chat_id) is not queue:
                    return False
                await put_queue(
                    chat_id, original_chat_id, file_path, candidate["title"],
                    candidate["duration_min"], "🔁 ᴀᴜᴛᴏᴘʟᴀʏ", vidid, 1, "audio", forceplay=True,
                )
                db[chat_id][0]["thumbnail"] = candidate.get("thumb")
                await self._set_playing_state(chat_id, False)
                asyncio.create_task(self._show_now_playing(chat_id, db[chat_id][0]))
                asyncio.create_task(self._log_autoplay(
                    original_chat_id, candidate["title"], candidate["duration_min"]
                ))
                return True
            except Exception as exc:
                LOGGER(__name__).warning(f"Autoplay candidate failed in {chat_id}: {exc}")
        return False

    async def change_stream(self, client, chat_id, skip_count=0):
        """One transition for natural endings, /skip and the player Skip button."""
        lock = _transition_locks.setdefault(chat_id, asyncio.Lock())
        if lock.locked():
            return None
        async with lock:
            check = db.get(chat_id)
            if not check:
                return False
            seed = None
            loop = await get_loop(chat_id)
            if skip_count:
                await set_loop(chat_id, 0)
                count = min(skip_count, len(check))
            elif loop:
                await set_loop(chat_id, loop - 1)
                count = 0
            else:
                count = 1
            for _ in range(count):
                seed = check.pop(0)
                try:
                    note_played(chat_id, seed.get("title"), seed.get("vidid"),
                                str(seed.get("by") or ""), seconds=int(seed.get("seconds") or 0))
                except Exception as exc:
                    LOGGER(__name__).warning(f"Autoplay history update failed: {exc}")
                await auto_clean(seed)

            while db.get(chat_id) is check:
                if not check:
                    if seed and await is_autoplay_on(chat_id):
                        if await self.autoplay_start(
                            chat_id, seed.get("chat_id", chat_id), seed.get("title"),
                            seed.get("vidid"), client=client,
                        ):
                            return True
                        if check:
                            continue
                    if db.get(chat_id) is check:
                        if seed and await is_autoplay_on(chat_id):
                            try:
                                await app.send_message(seed.get("chat_id", chat_id), fancy("♫ Autoplay: no related track is available right now."))
                            except Exception:
                                pass
                        await _clear_(chat_id)
                        try:
                            await client.leave_call(chat_id)
                        except Exception:
                            pass
                    return False

                item = check[0]
                queued = item["file"]
                video = item["streamtype"] == "video"
                try:
                    item["played"] = 0
                    if item.get("old_dur"):
                        item.update(dur=item["old_dur"], seconds=item["old_second"],
                                    speed_path=None, speed=1.0)
                    path = queued
                    if queued.startswith("live_"):
                        ok, path = await YouTube.video(item["vidid"], True)
                        if not ok:
                            raise RuntimeError("Live stream unavailable")
                    elif queued.startswith("vid_"):
                        path, _ = await YouTube.download(
                            item["vidid"], None, videoid=True, video=video, title=item["title"],
                        )
                        if not path:
                            raise RuntimeError("Track download failed")
                    elif queued.startswith("index_"):
                        path = item["vidid"]
                    if not path:
                        raise RuntimeError("Empty media path")
                    if db.get(chat_id) is not check or not check or check[0] is not item:
                        return False
                    stream = (
                        MediaStream(path, audio_parameters=AudioQuality.HIGH, video_parameters=VideoQuality.SD_480p)
                        if video else MediaStream(path, audio_parameters=AudioQuality.HIGH)
                    )
                    await client.play(chat_id, stream)
                    if db.get(chat_id) is not check or not check or check[0] is not item:
                        return False
                    if queued.startswith("vid_"):
                        try:
                            config.autoclean.remove(queued)
                        except ValueError:
                            pass
                        config.autoclean.append(path)
                        item["file"] = path
                    await self._set_playing_state(chat_id, video)
                except Exception as exc:
                    LOGGER(__name__).warning(f"Skipping unavailable track {item.get('vidid')}: {exc}")
                    if db.get(chat_id) is not check or not check or check[0] is not item:
                        return False
                    seed = check.pop(0)
                    remember_played(chat_id, seed.get("vidid"))
                    await auto_clean(seed)
                    continue
                try:
                    await self._show_now_playing(chat_id, item)
                except Exception as exc:
                    LOGGER(__name__).warning(f"Player card failed: {exc}")
                return True
        return False

    async def advance_stream(self, chat_id, count=1):
        assistant = await group_assistant(self, chat_id)
        return await self.change_stream(assistant, chat_id, skip_count=count)

    async def ping(self):
        pings = []
        for name in ["one", "two", "three", "four", "five"]:
            client = getattr(self, name, None)
            if client is None:
                continue
            try:
                value = getattr(client, "ping", None)
                if callable(value):
                    value = value()
                if asyncio.iscoroutine(value):
                    value = await value
                value = float(value)
            except Exception:
                continue
            if value <= 0:
                continue
            if value < 1:  # py-tgcalls can report seconds -> ms
                value *= 1000
            pings.append(value)
        return str(round(sum(pings) / len(pings), 3)) if pings else "0"

    async def start(self):
        LOGGER(__name__).info("Starting PyTgCalls Client...\n")
        if config.STRING1:
            await self.one.start()
        if config.STRING2:
            await self.two.start()
        if config.STRING3:
            await self.three.start()
        if config.STRING4:
            await self.four.start()
        if config.STRING5:
            await self.five.start()

    async def decorators(self):
        """Register one update handler per assistant (stream end, kicked, closed VC, left)."""
        for client in [self.one, self.two, self.three, self.four, self.five]:
            if client is None:
                continue

            @client.on_update()
            async def stream_handler(c, update):
                try:
                    c_id = getattr(update, "chat_id", None)
                    if not c_id:
                        return
                    t_name = type(update).__name__
                    if "ChatUpdate" in t_name:
                        status = str(getattr(update, "status", "")).upper()
                        if "KICKED" in status or "LEFT" in status or "CLOSED" in status:
                            await self.stop_stream(c_id)
                    elif "StreamEnd" in t_name or "StreamAudioEnded" in t_name or "StreamVideoEnded" in t_name:
                        # Video and audio can each emit an end event. Music advances on audio only.
                        stream_type = getattr(update, "stream_type", None)
                        kind = str(getattr(stream_type, "name", stream_type)).upper()
                        if "VIDEO" in kind or "VIDEO" in t_name.upper():
                            return
                        await self.change_stream(c, c_id)
                except Exception as exc:
                    LOGGER(__name__).warning(f"PyTgCalls update handler error: {exc}")


Classy = Call()
