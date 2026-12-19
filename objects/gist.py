from requests import Response

from constants.gist import URL_GIST
from objects.session import Session


class Gist:
    def __init__(self, id: str, name: str):
        self.id   = id
        self.name = name

    def update(self, session: Session, content: str) -> Response:
        body = {"files": {
            self.name: {"content": content}
        }}
        return session.request_patch(URL_GIST.format(id=self.id), body)
