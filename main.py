import os
import time

from dotenv import load_dotenv

from modules.format import _format_stars, format_record
from modules.lang import user_lang, user_repo, user_star
from objects.gist import Gist
from objects.session import Session

load_dotenv()

interval = int(os.getenv("UPDATE_INTERVAL"))
session  = Session(
    username=os.getenv("GITHUB_USERNAME"),
    token   =os.getenv("GITHUB_TOKEN")
)
languages = Gist(
    id  =os.getenv("LANGUAGES_ID"),
    name=os.getenv("LANGUAGES_NAME")
)
popular = Gist(
    id  =os.getenv("POPULAR_ID"),
    name=os.getenv("POPULAR_NAME")
)

def update():
    print("Reading Repositories...")
    repositories   = user_repo    (session)
    popular_data   = user_star    (session,      repositories)
    popular_format = format_record(popular_data, _format_stars)
    print("Reading Languages...")
    languages_data   = user_lang    (session, repositories)
    languages_format = format_record(languages_data)
    print("Updating Gist...")
    languages.update(session, languages_format)
    popular.update  (session, popular_format)
    print("Gist Updated")

if __name__ == "__main__":
    while True:
        try:
            update()
        except Exception as exception:  # noqa: BLE001
            print(f"Update Failed: {exception}")
        time.sleep(interval - (time.time() % interval))
