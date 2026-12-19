import os
import time

from dotenv import load_dotenv

from modules.format import format_record
from modules.lang import user_lang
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
    print("Reading Languages...")
    languages = user_lang(session)
    formatted = format_record(languages)
    print("Updating Gist...")
    gist.update(session, formatted)
    print("Gist Updated")

if __name__ == "__main__":
    while True:
        try:
            update()
        except Exception as exception:  # noqa: BLE001
            print(f"Update Failed: {exception}")
        time.sleep(interval - (time.time() % interval))
