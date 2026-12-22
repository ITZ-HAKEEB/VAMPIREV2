<h1 align="center"><a href="https://t.me/Classy_MusicBot">✦ 𝐂𝐥𝐚𝐬𝐬𝐲 𝐗 𝐌𝐮𝐬𝐢𝐜 ✦</a></h1>
<p align="center"><b>One voice chat. Everyone’s playlist.</b><br>Audio · Video · Live streams · Autoplay</p>

<p align="center">
  <a href="https://t.me/Classy_MusicBot"><img src="https://raw.githubusercontent.com/TEAM-ISTKHAR/ClassyMusic/main/.github/classy-x-music.webp" width="320" alt="Classy X Music • Open the bot in Telegram"></a>
</p>

<p align="center">
  <a href="https://t.me/Classy_MusicBot"><img alt="Open bot DM" src="https://img.shields.io/badge/Open%20bot%20DM-2089C5?style=for-the-badge&amp;logo=telegram&amp;logoColor=white"></a>
  <a href="https://t.me/Classy_MusicBot?startgroup=true"><img alt="Add to group" src="https://img.shields.io/badge/Add%20to%20group-8654AD?style=for-the-badge&amp;logo=telegram&amp;logoColor=white"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/fork"><img alt="Fork repo" src="https://img.shields.io/badge/Fork%20repo-433956?style=for-the-badge&amp;logo=github&amp;logoColor=white"></a>
</p>

<p align="center">
  <a href="https://t.me/betabot_hub"><img alt="Updates" src="https://img.shields.io/badge/Updates-8654AD?style=for-the-badge&amp;logo=telegram&amp;logoColor=white"></a>
  <a href="https://t.me/betabot_support"><img alt="Support Group" src="https://img.shields.io/badge/Support%20Group-2089C5?style=for-the-badge&amp;logo=telegram&amp;logoColor=white"></a>
  <a href="https://t.me/NotyAlexx"><img alt="Get Help" src="https://img.shields.io/badge/Get%20Help-A74878?style=for-the-badge&amp;logo=telegram&amp;logoColor=white"></a>
</p>

<p align="center"><a href="https://t.me/Classy_MusicBot"><b>@Classy_MusicBot</b></a>　·　<a href="https://github.com/TEAM-ISTKHAR">TEAM-ISTKHAR</a></p>

<p align="center">
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/forks"><img alt="Total forks" src="https://img.shields.io/github/forks/TEAM-ISTKHAR/ClassyMusic?style=flat-square&amp;label=Total%20forks&amp;labelColor=302a43&amp;color=efacc8"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/TEAM-ISTKHAR/ClassyMusic?style=flat-square&amp;label=Stars&amp;labelColor=302a43&amp;color=ffc978"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/watchers"><img alt="Watchers" src="https://img.shields.io/github/watchers/TEAM-ISTKHAR/ClassyMusic?style=flat-square&amp;label=Watchers&amp;labelColor=302a43&amp;color=b9adff"></a><br>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/graphs/contributors"><img alt="Contributors" src="https://img.shields.io/github/contributors/TEAM-ISTKHAR/ClassyMusic?style=flat-square&amp;label=Contributors&amp;labelColor=302a43&amp;color=90ddd2"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/issues"><img alt="Open issues" src="https://img.shields.io/github/issues/TEAM-ISTKHAR/ClassyMusic?style=flat-square&amp;label=Open%20issues&amp;labelColor=302a43&amp;color=efacc8"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/TEAM-ISTKHAR/ClassyMusic?style=flat-square&amp;label=Last%20commit&amp;labelColor=302a43&amp;color=b9adff"></a>
</p>

---

## About Classy X Music

Pass the playlist around without leaving Telegram. Queue a favourite, switch from audio to video, or let autoplay pick the next song when the room goes quiet. Anonymous group admins can request a track with `/play` and stay credited as **Anonymous Admin**.

## 01　Play a track

[Add Classy X Music to your group](https://t.me/Classy_MusicBot?startgroup=true), start a voice chat and send `/play Yaad Na Aaye`. Anyone in the group can follow the song from the player.

> **▣ Streaming**

> **▣ Title** · Akull — Yaad Na Aaye  
> **▣ Duration** · 3:26  
> **▣ Requested By** · Istkhar

| In the chat | What happens |
| --- | --- |
| `/play song name` | Play audio or add it to the queue |
| `/vplay song name` | Play the video in voice chat |
| `/queue` · `/skip` | See what’s next or skip the current track |
| `/pause` · `/resume` · `/stop` | Control playback |
| `/autoplay` | Choose whether similar songs play when the queue ends |
| `/help` | Browse all commands |

For announcements, follow [@betabot_hub](https://t.me/betabot_hub). Ask the [support group](https://t.me/betabot_support) or [message @NotyAlexx](https://t.me/NotyAlexx) for help.

## 02　Host your own bot

<p align="center">
  <a href="#railway"><img alt="Railway" src="https://img.shields.io/badge/Railway-39304F?style=for-the-badge&amp;logo=railway&amp;logoColor=white"></a>
  <a href="#ubuntu-vps"><img alt="Ubuntu VPS" src="https://img.shields.io/badge/Ubuntu%20VPS-BD512C?style=for-the-badge&amp;logo=ubuntu&amp;logoColor=white"></a>
  <a href="#heroku"><img alt="Heroku" src="https://img.shields.io/badge/Heroku-7652A3?style=for-the-badge&amp;logo=heroku&amp;logoColor=white"></a>
</p>

**Prepare your Telegram accounts first.** Add the bot to a private log group where it can send messages. Set `LOGGER_ID` to the new group ID and restart. The log group needs neither an assistant nor an active voice chat. Use a dedicated assistant account. Automatic leaving is enabled by default.

| Required variable | Value |
| --- | --- |
| `API_ID` · `API_HASH` | Telegram application credentials from [my.telegram.org](https://my.telegram.org) |
| `BOT_TOKEN` | Your own bot token from [BotFather](https://t.me/BotFather) |
| `STRING_SESSION` | Private Pyrogram v2 session for the assistant |
| `MONGO_DB_URI` | MongoDB connection string |
| `LOGGER_ID` | Numeric log group ID, including the minus sign |
| `OWNER_ID` | Your own numeric Telegram user ID. This account can run shell and Python commands. |

Keep secrets in the hosting dashboard or a private `.env`. Never commit them. See [sample.env](https://github.com/TEAM-ISTKHAR/ClassyMusic/blob/main/sample.env) for optional API keys and support links. There are no scheduled promotions.

**Get the code once.** Open a Bash terminal with Git installed. Copy each command separately, in order. Stay in the same terminal and follow just one hosting guide.

```bash
git clone https://github.com/TEAM-ISTKHAR/ClassyMusic.git
```


```bash
cd ClassyMusic
```

### Railway

Open the [Railway dashboard](https://railway.com/dashboard). Create an empty project with one empty service and add the seven values under **Variables**. With the [Railway CLI](https://docs.railway.com/cli/deploying) installed, sign in and select that project and service.

```bash
railway login
```


```bash
railway link
```

Deploy from the repository root. The [Dockerfile](https://github.com/TEAM-ISTKHAR/ClassyMusic/blob/main/Dockerfile) starts the player with `bash start`. No public domain is needed.

```bash
railway up -d
```


```bash
railway logs
```

### Ubuntu VPS

On Ubuntu 24.04, install Python, FFmpeg and tmux. If Git is missing, install it with `sudo apt install git` before cloning.

```bash
sudo apt update
```


```bash
sudo apt install -y python3 python3-venv python3-pip ffmpeg tmux nano
```


```bash
python3 -m venv .venv
```


```bash
source .venv/bin/activate
```


```bash
python -m pip install -r requirements.txt
```

Create the private settings file without overwriting an existing one.

```bash
cp -n sample.env .env
```


```bash
chmod 600 .env
```


```bash
nano .env
```

Fill in all seven values. Save with **Ctrl+O**, **Enter**, then **Ctrl+X**. Start the player in the background.

```bash
tmux new-session -d -s classy 'source .venv/bin/activate && bash start'
```

View the running bot. To detach without stopping playback, press **Ctrl+B**, then **D**.

```bash
tmux attach -t classy
```

### Heroku

Use the [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli) and the repository’s [worker configuration](https://github.com/TEAM-ISTKHAR/ClassyMusic/blob/main/heroku.yml). Choose a worker plan that fits your budget before scaling.

```bash
heroku login
```


```bash
heroku create
```


```bash
heroku stack:set container
```

Open the new app in the [Heroku dashboard](https://dashboard.heroku.com/apps) and enter the seven values under **Settings → Config Vars**. Then deploy and start one worker.

```bash
git push heroku main
```


```bash
heroku ps:scale worker=1
```


```bash
heroku logs --tail --dyno worker
```

---

**Sound check**　Send `/ping` to your own bot. Start a group voice chat and try `/play Yaad Na Aaye`. If the startup log is missing, check the numeric group ID and bot permissions. A failed log message does not stop playback.

<p align="center"><a href="https://t.me/Classy_MusicBot">♫ Open Classy X Music</a>　·　<a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/issues">Report a problem</a>　·　<a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/commits/main">Commit history</a></p>

<sub>Maintained by <a href="https://github.com/TEAM-ISTKHAR">TEAM-ISTKHAR</a>. Based on AnonXMusic by AnonymousX1025, with thanks to Team Yukki.</sub>
