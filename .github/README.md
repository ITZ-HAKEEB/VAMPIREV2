<h1 align="center"><a href="https://t.me/Classy_MusicBot">✦ 𝐂𝐥𝐚𝐬𝐬𝐲 𝐗 𝐌𝐮𝐬𝐢𝐜 ✦</a></h1>
<p align="center"><b>One voice chat. Everyone’s playlist.</b><br>Audio · Video · Live streams · Autoplay</p>

<p align="center">
  <a href="https://t.me/Classy_MusicBot"><img src="https://raw.githubusercontent.com/TEAM-ISTKHAR/ClassyMusic/main/.github/classy-x-music.webp" width="300" alt="Classy X Music"></a>
</p>

<p align="center">
  <a href="https://t.me/Classy_MusicBot"><img alt="Open Bot" src="https://img.shields.io/badge/Open%20Bot-2089C5?style=for-the-badge&logo=telegram&logoColor=white"></a>
  <a href="https://t.me/Classy_MusicBot?startgroup=true"><img alt="Add to Group" src="https://img.shields.io/badge/Add%20to%20Group-8654AD?style=for-the-badge&logo=telegram&logoColor=white"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/fork"><img alt="Fork" src="https://img.shields.io/badge/Fork%20Repo-433956?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

<p align="center">
  <a href="https://t.me/betabot_hub"><img alt="Updates" src="https://img.shields.io/badge/Updates-8654AD?style=for-the-badge&logo=telegram&logoColor=white"></a>
  <a href="https://t.me/betabot_support"><img alt="Support" src="https://img.shields.io/badge/Support-2089C5?style=for-the-badge&logo=telegram&logoColor=white"></a>
  <a href="https://t.me/NotyAlexx"><img alt="Owner" src="https://img.shields.io/badge/Owner-A74878?style=for-the-badge&logo=telegram&logoColor=white"></a>
</p>

<p align="center">
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/TEAM-ISTKHAR/ClassyMusic?style=flat-square&label=Stars&labelColor=302a43&color=ffc978"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/forks"><img alt="Forks" src="https://img.shields.io/github/forks/TEAM-ISTKHAR/ClassyMusic?style=flat-square&label=Forks&labelColor=302a43&color=efacc8"></a>
  <a href="https://github.com/TEAM-ISTKHAR/ClassyMusic/commits/main"><img alt="Last Commit" src="https://img.shields.io/github/last-commit/TEAM-ISTKHAR/ClassyMusic?style=flat-square&label=Updated&labelColor=302a43&color=b9adff"></a>
</p>

## Commands

| Command | Description |
| --- | --- |
| `/play` | Play audio or add to queue |
| `/vplay` | Play video in voice chat |
| `/queue` · `/skip` | View queue or skip track |
| `/pause` · `/resume` · `/stop` | Control playback |
| `/autoplay` | Toggle similar songs when queue ends |
| `/help` | Show all commands |

## Deploy to Heroku

<p align="center">
  <a href="https://heroku.com/deploy?template=https://github.com/TEAM-ISTKHAR/ClassyMusic">
    <img src="https://www.herokucdn.com/deploy/button.svg" alt="Deploy to Heroku" height="45">
  </a>
</p>

## Required Variables

| Variable | Value |
| --- | --- |
| `API_ID` · `API_HASH` | From [my.telegram.org](https://my.telegram.org) |
| `BOT_TOKEN` | From [BotFather](https://t.me/BotFather) |
| `STRING_SESSION` | Pyrogram v2 session string |
| `MONGO_DB_URI` | MongoDB connection string |
| `LOGGER_ID` | Private log group ID (with `-`) |
| `OWNER_ID` | Your Telegram user ID |

## VPS Quick Deploy

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip ffmpeg tmux
git clone [https://github.com/TEAM-ISTKHAR/ClassyMusic.git](https://github.com/TEAM-ISTKHAR/ClassyMusic.git) && cd ClassyMusic
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp sample.env .env && nano .env
tmux new-session -d -s classy 'source .venv/bin/activate && bash start'
