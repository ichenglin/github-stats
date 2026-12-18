from collections import Counter

from objects.session import Session


def repo_lang(session: Session, repository: str) -> dict:
    response = session.get_request(f"https://api.github.com/repos/{session.username}/{repository}/languages")
    return (response.json() if (response.status_code == 200) else {})

def user_repo(session: Session) -> list:
    return session.get_list("https://api.github.com/user/repos", {"affiliation": "owner"})

def user_lang(session: Session) -> dict:
    repositories = user_repo(session)
    languages    = Counter()
    for repository in repositories:
        language  =  repo_lang(session, repository["name"])
        languages += Counter(language)
    return languages