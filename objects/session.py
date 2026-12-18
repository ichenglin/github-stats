import requests


class Session:
    def __init__(self, username: str, token: str):
        self.username = username
        self.token    = token

    def get_list(self, url: str, params: (dict | None) = None) -> list:
        params  = {"per_page": 100, **(params or {})}
        results = []
        while url:
            response = self.get_request(url, params)
            if (response.status_code != 200):
                break
            results.extend(response.json())
            url = response.links.get("next", {}).get("url")
        return results
        
    def get_request(self, url: str, params: (dict | None) = None) -> requests.Response:
        return requests.get(url, headers=self.get_header(), params=params)

    def get_header(self) -> dict:
        return {
            "Accept":               "application/vnd.github+json",
            "Authorization":        f"Bearer {self.token}",
            "X-GitHub-Api-Version": "2026-03-10"
        }
