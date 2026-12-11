import sys
from dataclasses import dataclass

import httpx
from bs4 import BeautifulSoup


@dataclass
class Article:
    title: str | None
    description: str | None
    content: str | None


def parse_article(html: str) -> Article:
    soup = BeautifulSoup(html, "html.parser")
    title = soup.find("title")

    if title is not None:
        title_text = title.get_text()
    else:
        title_text = None

    meta_description = soup.find("meta", attrs={"name": "description"})

    if meta_description is not None:
        meta_description_text = meta_description.get("content", None)

        if not isinstance(meta_description_text, str):
            meta_description_text = None
    else:
        meta_description_text = None

    content_tags_list = ["article", "main", "body"]

    for tag in content_tags_list:
        content = soup.find(tag)
        if content is not None:
            content = content.get_text(separator="\n", strip=True)
            break
    else:
        content = None

    return Article(title=title_text, description=meta_description_text, content=content)


def main() -> None:
    if len(sys.argv) < 2:
        print("Please provide a URL")
        return

    url = sys.argv[1]

    try:
        response = httpx.get(url)
        response.raise_for_status()
    except httpx.RequestError as error:
        print(f"Request failed: {error}")
    except httpx.HTTPStatusError as error:
        print(error)
    else:
        parsed_article = parse_article(response.text)
        print(parsed_article)
