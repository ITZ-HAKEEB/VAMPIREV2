from VampireMusic.core.bot import Classy
from VampireMusic.core.dir import dirr
from VampireMusic.core.git import git
from VampireMusic.core.userbot import Userbot
from VampireMusic.misc import dbb, heroku

from .logging import LOGGER

dirr()
git()
dbb()
heroku()

app = Classy()
userbot = Userbot()


from .platforms import *

Apple = AppleAPI()
Carbon = CarbonAPI()
SoundCloud = SoundAPI()
Spotify = SpotifyAPI()
Resso = RessoAPI()
Telegram = TeleAPI()
YouTube = YouTubeAPI()
