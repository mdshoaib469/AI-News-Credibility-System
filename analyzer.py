
from urllib.parse import urlparse

from services.article_extractor import extract_article
from services.source_checker import check_source
from services.claim_extractor import extract_claims
from services.evidence_retriever import retrieve_evidence
from services.claim_verifier import verify_claim


def analyze_news(article_url="", article_text="", article_title=""):

    article_url = (article_url or "").strip()
    article_text = (article_text or "").strip()
    article_title = (article_title or "").strip()

    if not article_url and not article_text:
        raise ValueError("Please enter a news URL or paste news content.")

    # Step 1: Extract article content when only a URL is provided
    if not article_text and article_url:
        parsed = urlparse(article_url)

        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("Please enter a valid HTTP or HTTPS URL.")

        article = extract_article(article_url)

        if not article.get("success"):
            raise ValueError(article.get("error", "Article extraction failed."))

        article_text = article.get("content", "")
        article_title = article.get("title") or article_title

    # Step 2: Check publisher information if a URL was provided
    source_info = None

    if article_url:
        parsed = urlparse(article_url)

        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("Please enter a valid HTTP or HTTPS URL.")

        source_info = check_source(article_url)

    # Step 3: Extract factual claim candidates
    claims = extract_claims(article_text)

    # Step 4: Prepare evidence results
    evidence_results = retrieve_evidence(claims)

    # Step 5: Verify each claim against available evidence
    verification_results = [
        verify_claim(item) for item in evidence_results
    ]

    return {
        "title": article_title or "Untitled News Article",
        "url": article_url,
        "content": article_text,
        "source_info": source_info,
        "claims": claims,
        "results": verification_results
    }
