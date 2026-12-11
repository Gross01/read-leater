import sys

import httpx
from bs4 import BeautifulSoup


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
        print(response.text)
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.find("title")

        if title is not None:
            print(title.get_text())

        meta_description = soup.find("meta", attrs={"name": "description"})

        if meta_description is not None:
            print(meta_description.get("content", "No description"))
        else:
            print("No description")

        content_tags_list = ["article", "main", "body"]

        for tag in content_tags_list:
            content = soup.find(tag)
            if content is not None:
                print(content.get_text(separator="\n", strip=True))
                break
        else:
            print("There is no content in this article")
