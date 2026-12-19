import os

from dotenv import load_dotenv

from modules.format import format_record
from modules.lang import user_lang
from objects.session import Session

load_dotenv()

session = Session(
    username=os.getenv("GITHUB_USERNAME"),
    token   =os.getenv("GITHUB_TOKEN")
)

lang = user_lang(session, 10)
print(format_record(lang))
