import os

from dotenv import load_dotenv

from modules.format import format_record
from modules.lang import user_lang
from objects.gist import Gist
from objects.session import Session

load_dotenv()

session = Session(
    username=os.getenv("GITHUB_USERNAME"),
    token   =os.getenv("GITHUB_TOKEN")
)
gist = Gist(
    id  =os.getenv("GIST_ID"),
    name=os.getenv("GIST_NAME")
)

lang    = user_lang(session, 10)
display = format_record(lang)
gist.update(session, display)
print(display)