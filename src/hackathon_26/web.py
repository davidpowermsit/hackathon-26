import httpx
from bs4 import BeautifulSoup


class Wikibee:
    def __init__(self) -> None:
        headers = {"User-Agent": "MSITSEPHACK26 (davidpowermsit@gmail.com)"}
        self.client = httpx.Client(headers=headers, follow_redirects=True)

    def close(self) -> None:
        self.client.close()

    def __enter__(self) -> "Wikibee":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()

    def get_links_on_page(self, url: str) -> tuple[str, list[tuple[str, str]]]:
        """
        TODO: Is page_title needed, or can we remove it?
        """
        response = self.client.get(url)

        soup = BeautifulSoup(response.content, "html.parser")

        title_tag = soup.title
        page_title = title_tag.get_text(strip=True) if title_tag else ""
        wiki_page = [
            (str(a["href"]), a.get_text(strip=True))
            for a in soup.find_all("a", href=True)
            if str(a["href"]).startswith("https://en.wikipedia.org/wiki/")
        ]

        return page_title, wiki_page
