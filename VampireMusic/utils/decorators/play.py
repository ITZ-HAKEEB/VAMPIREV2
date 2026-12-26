import asyncio

from pyrogram.enums import ChatMemberStatus
from pyrogram.errors import (
    ChatAdminRequired,
    InviteRequestSent,
    UserAlreadyParticipant,
    UserNotParticipant,
)
from pyrogram.types import InlineKeyboardMarkup

from VampireMusic import YouTube, app
from VampireMusic.misc import SUDOERS
from VampireMusic.utils.database import (
    get_assistant,
    get_cmode,
    get_lang,
    get_playmode,
    get_playtype,
    is_active_chat,
    is_maintenance,
)
from VampireMusic.utils.inline import botplaylist_markup
from config import PLAYLIST_IMG_URL, SUPPORT_CHAT, adminlist
from strings import get_string

links = {}


def anonymous_admin(message):
    # Only the group's own sender identity is an anonymous group admin.
    return bool(message.sender_chat and message.sender_chat.id == message.chat.id)


async def can_choose_track(query, requester):
    if str(requester) != "0":
        return str(query.from_user.id) == str(requester)
    # Telegram cannot identify which anonymous admin sent the command.
    try:
        member = await app.get_chat_member(query.message.chat.id, query.from_user.id)
        return member.status in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER)
    except Exception:
        return False


def PlayWrapper(command):
    async def wrapper(client, message):
        language = await get_lang(message.chat.id)
        _ = get_string(language)
        anonymous = anonymous_admin(message)
        if not anonymous and (message.sender_chat or not message.from_user):
            return await message.reply_text(_["general_3"])

        if await is_maintenance() is False:
            if anonymous or message.from_user.id not in SUDOERS:
                return await message.reply_text(
                    text=f"{app.mention} ɪs ᴜɴᴅᴇʀ ᴍᴀɪɴᴛᴇɴᴀɴᴄᴇ, ᴠɪsɪᴛ <a href={SUPPORT_CHAT}>sᴜᴘᴘᴏʀᴛ ᴄʜᴀᴛ</a> ғᴏʀ ᴋɴᴏᴡɪɴɢ ᴛʜᴇ ʀᴇᴀsᴏɴ.",
                    disable_web_page_preview=True,
                )

        try:
            await message.delete()
        except:
            pass

        audio_telegram = (
            (message.reply_to_message.audio or message.reply_to_message.voice)
            if message.reply_to_message
            else None
        )
        video_telegram = (
            (message.reply_to_message.video or message.reply_to_message.document)
            if message.reply_to_message
            else None
        )
        url = await YouTube.url(message)
        if audio_telegram is None and video_telegram is None and url is None:
            if len(message.command) < 2:
                if "stream" in message.command:
                    return await message.reply_text(_["str_1"])
                buttons = botplaylist_markup(_)
                return await message.reply_photo(
                    photo=PLAYLIST_IMG_URL,
                    caption=_["play_18"],
                    reply_markup=InlineKeyboardMarkup(buttons),
                )
        if message.command[0][0] == "c":
            chat_id = await get_cmode(message.chat.id)
            if chat_id is None:
                return await message.reply_text(_["setting_7"])
            try:
                chat = await app.get_chat(chat_id)
            except:
                return await message.reply_text(_["cplay_4"])
            channel = chat.title
        else:
            chat_id = message.chat.id
            channel = None
        playmode = await get_playmode(message.chat.id)
        playty = await get_playtype(message.chat.id)
        if not anonymous and playty != "Everyone":
            if message.from_user.id not in SUDOERS:
                admins = adminlist.get(message.chat.id)
                if not admins:
                    return await message.reply_text(_["admin_13"])
                else:
                    if message.from_user.id not in admins:
                        return await message.reply_text(_["play_4"])
        if message.command[0][0] == "v":
            video = True
        else:
            if "-v" in message.text:
                video = True
            else:
                video = True if message.command[0][1] == "v" else None
        if message.command[0][-1] == "e":
            if not await is_active_chat(chat_id):
                return await message.reply_text(_["play_16"])
            fplay = True
        else:
            fplay = None

        if not await is_active_chat(chat_id):
            userbot = await get_assistant(chat_id)
            join_status = None
            try:
                member = await userbot.get_chat_member(chat_id, "me")
                status = member.status
                if status in (ChatMemberStatus.BANNED, ChatMemberStatus.RESTRICTED):
                    return await message.reply_text(
                        _["call_2"].format(
                            app.mention, userbot.id, userbot.name, userbot.username
                        )
                    )
                # get_chat_member can return LEFT instead of raising
                # UserNotParticipant. Treat LEFT as a signal to join.
                if status == ChatMemberStatus.LEFT:
                    join_status = "not_joined"
            except UserNotParticipant:
                join_status = "not_joined"
            except ChatAdminRequired:
                return await message.reply_text(_["call_1"])
            except Exception:
                # A fresh assistant session may not have this chat in its peer
                # cache yet. Continue through the invite-link join path.
                join_status = "not_joined"

            if join_status == "not_joined":
                progress = await message.reply_text(
                    "⏳ <b>Assistant ko group invite link bhej di gayi hai.</b>\n"
                    "Assistant join kar raha hai... aapka song abhi play hoga."
                )
                try:
                    if chat_id in links:
                        invitelink = links[chat_id]
                    else:
                        target_chat = await app.get_chat(chat_id)
                        if target_chat.username:
                            invitelink = target_chat.username
                        else:
                            # The main bot must be admin with Invite Users
                            # permission to export a private-group invite link.
                            invitelink = await app.export_chat_invite_link(chat_id)

                    try:
                        await userbot.join_chat(invitelink)
                    except UserAlreadyParticipant:
                        pass
                    except InviteRequestSent:
                        # Approve the assistant's pending request using the
                        # bot account. This requires the bot to be admin and
                        # allowed to invite/approve members.
                        await app.approve_chat_join_request(chat_id, userbot.id)
                        await asyncio.sleep(2)

                    # Confirm the assistant really joined before continuing
                    # into the playback command.
                    member = await userbot.get_chat_member(chat_id, "me")
                    if member.status in (
                        ChatMemberStatus.LEFT,
                        ChatMemberStatus.BANNED,
                        ChatMemberStatus.RESTRICTED,
                    ):
                        raise RuntimeError("Assistant is not an active group member")

                    links[chat_id] = invitelink
                    await progress.edit_text(
                        "✅ <b>Assistant successfully joined the group!</b>"
                    )
                    await asyncio.sleep(1)
                    await progress.delete()
                except Exception as e:
                    try:
                        await progress.edit_text(
                            "❌ <b>Assistant group mein join nahi kar pa raha hai.</b>\n"
                            "Please manually add the Assistant to your group, "
                            "then send /play again.\n"
                            f"<code>{type(e).__name__}</code>"
                        )
                    except Exception:
                        await message.reply_text(
                            "❌ <b>Assistant group mein join nahi kar pa raha hai.</b>\n"
                            "Please manually add the Assistant to your group, "
                            "then send /play again."
                        )
                    return

            try:
                await userbot.resolve_peer(chat_id)
            except Exception:
                pass

        return await command(
            client,
            message,
            _,
            chat_id,
            video,
            channel,
            playmode,
            url,
            fplay,
        )

    return wrapper
