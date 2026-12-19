import os

from dotenv import load_dotenv

from modules.gist import gist_format
from modules.lang import user_lang
from objects.session import Session

load_dotenv()

session = Session(
    username=os.getenv("GITHUB_USERNAME"),
    token   =os.getenv("GITHUB_TOKEN")
)

lang = user_lang(session)
print(gist_format(lang))
