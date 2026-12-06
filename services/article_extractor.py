
import requests
import trafilatura
from bs4 import BeautifulSoup


def extract_article(url):
    try:
        downloaded = trafilatura.fetch_url(url)

        if not downloaded:
            return {
                "success": False,
                "error": "Unable to download the article."
            }

        content = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=True
        )

        soup = BeautifulSoup(downloaded, "html.parser")

        title_tag = soup.find("title")
        title = title_tag.get_text(strip=True) if title_tag else "Untitled Article"

        if not content:
            return {
                "success": False,
                "error": "No article content could be extracted."
            }

        return {
            "success": True,
            "title": title,
            "content": content,
            "url": url
        }

    except requests.RequestException as error:
        return {
            "success": False,
            "error": str(error)
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
