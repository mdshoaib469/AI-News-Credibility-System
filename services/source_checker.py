
from urllib.parse import urlparse, urljoin
import requests
from bs4 import BeautifulSoup


def check_source(url):
    try:
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
            return {
                "success": False,
                "error": "Please provide a valid HTTP or HTTPS article URL."
            }

        domain = parsed_url.hostname.lower()

        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; NewsCredibilityAnalyzer/1.0)"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15,
            allow_redirects=True
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        def get_meta(*names):
            for name in names:
                tag = soup.find("meta", attrs={"name": name})
                if not tag:
                    tag = soup.find("meta", attrs={"property": name})
                if tag and tag.get("content"):
                    return tag["content"].strip()
            return None

        title_tag = soup.find("title")
        title = title_tag.get_text(strip=True) if title_tag else None

        author = get_meta("author", "article:author")
        published_date = get_meta(
            "article:published_time",
            "datePublished",
            "pubdate"
        )

        publisher = get_meta("og:site_name", "application-name")

        page_links = [
            urljoin(response.url, link.get("href", ""))
            for link in soup.find_all("a", href=True)
        ]

        has_about = any(
            "about" in urlparse(link).path.lower()
            for link in page_links
        )

        has_contact = any(
            "contact" in urlparse(link).path.lower()
            for link in page_links
        )

        return {
            "success": True,
            "domain": domain,
            "publisher": publisher,
            "title": title,
            "author": author,
            "published_date": published_date,
            "uses_https": response.url.startswith("https://"),
            "has_about_page_link": has_about,
            "has_contact_page_link": has_contact,
            "final_url": response.url
        }

    except requests.RequestException as error:
        return {
            "success": False,
            "error": f"Could not inspect website: {error}"
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
