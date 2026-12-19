from collections import Counter

from constants.lang import URL_LANG, URL_REPO
from objects.session import Session


def repo_lang(session: Session, repository: str) -> dict:
    response = session.request_get(URL_LANG.format(
        username  =session.username,
        repository=repository
    ))
    return (response.json() if (response.status_code == 200) else {})

def user_repo(session: Session, max_repo: (int | None) = None) -> list:
    return session.request_get_list(URL_REPO, {"affiliation": "owner"})[:max_repo]

def user_lang(session: Session, repositories: list[dict]) -> dict:
    languages = Counter()
    for repository in repositories:
        language  =  repo_lang(session, repository["name"])
        languages += Counter(language)
    return languages

def user_star(session: Session, repositories: list[dict]) -> dict:
    public = filter((lambda repository: (repository["visibility"] == "public")), repositories)
    return {repository["name"]: repository["stargazers_count"] for repository in public}
