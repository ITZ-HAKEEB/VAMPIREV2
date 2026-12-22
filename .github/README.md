# Classy Music

Telegram voice chat player for groups and channels. Start a voice chat, then send
`/play song name` for audio or `/vplay song name` for video. Use `/queue` to see
what’s next and `/autoplay` to manage recommendations.

## Deploy on a VPS

Use Python 3.11, Git and FFmpeg (including ffprobe).

```bash
git clone https://github.com/TEAM-ISTKHAR/ClassyMusic.git
cd ClassyMusic
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n sample.env .env
nano .env
bash start
```

Fill in every field above the optional section of [sample.env](https://github.com/TEAM-ISTKHAR/ClassyMusic/blob/main/sample.env).
Use your own numeric Telegram OWNER_ID. This account can run shell and Python commands.
Add the bot and assistant to the log group, grant the required admin rights and start its voice chat.
Keep session strings, keys and cookies private. Set SHRUTI_API_KEYS (comma-separated),
RITESH_API_KEY or YT_API_KEY in the deployment environment if using those keys.
Set SUPPORT_CHAT, CHAT_GROUP, SUPPORT_CHANNEL and OWNER_USERNAME to customize the links.
Scheduled promotion is off by default. AUTO_GCAST=true sends it on startup and every six hours.

[Deploy on Heroku](https://dashboard.heroku.com/new?template=https://github.com/TEAM-ISTKHAR/ClassyMusic)

## Credits

Based on AnonXMusic by AnonymousX1025. Thanks to [Team Yukki](https://github.com/TeamYukki/YukkiMusicBot).
