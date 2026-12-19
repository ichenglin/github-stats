import os
import time

from dotenv import load_dotenv

from modules.format import format_record
from modules.lang import user_lang, user_repo
from objects.gist import Gist
from objects.session import Session

load_dotenv()

interval = int(os.getenv("UPDATE_INTERVAL"))
session  = Session(
    username=os.getenv("GITHUB_USERNAME"),
    token   =os.getenv("GITHUB_TOKEN")
)
gist = Gist(
    id  =os.getenv("GIST_ID"),
    name=os.getenv("GIST_NAME")
)

def update():
    print("Reading Repositories...")
    repositories = user_repo(session)
    print("Reading Languages...")
    languages     = user_lang(session, repositories)
    languages_fmt = format_record(languages)
    print("Updating Gist...")
    gist.update(session, languages_fmt)
    print("Gist Updated")

if __name__ == "__main__":
    while True:
        try:
            update()
        except Exception as exception:  # noqa: BLE001
            print(f"Update Failed: {exception}")
        time.sleep(interval - (time.time() % interval))
