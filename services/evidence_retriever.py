
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_FACT_CHECK_API_KEY")

API_URL = (
    "https://factchecktools.googleapis.com/"
    "v1alpha1/claims:search"
)


def search_fact_checks(claim):

    if not API_KEY:
        return {
            "success": False,
            "error": "Google Fact Check API key is missing.",
            "fact_checks": []
        }

    params = {
        "query": claim,
        "languageCode": "en",
        "pageSize": 5,
        "key": API_KEY
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=20
        )

        if not response.ok:
            try:
                error_data = response.json()
                error_message = error_data.get(
                    "error", {}
                ).get("message", "Unknown Google API error")

                error_reason = error_data.get(
                    "error", {}
                ).get("status", "Unknown status")

            except ValueError:
                error_message = "Could not read Google error response."
                error_reason = "Unknown status"

            print("Google API HTTP Status:", response.status_code)
            print("Google API Error Reason:", error_reason)
            print("Google API Error Message:", error_message)

            return {
                "success": False,
                "error": (
                    f"Google API {response.status_code}: "
                    f"{error_reason} - {error_message}"
                ),
                "fact_checks": []
            }

        data = response.json()

        fact_checks = []

        for item in data.get("claims", []):
            reviews = item.get("claimReview", [])

            for review in reviews:
                publisher = review.get("publisher", {})

                fact_checks.append({
                    "matched_claim": item.get("text", ""),
                    "claimant": item.get("claimant", ""),
                    "claim_date": item.get("claimDate", ""),
                    "publisher": publisher.get("name", ""),
                    "publisher_site": publisher.get("site", ""),
                    "title": review.get("title", ""),
                    "rating": review.get("textualRating", ""),
                    "review_date": review.get("reviewDate", ""),
                    "url": review.get("url", ""),
                    "language": review.get("languageCode", "")
                })

        return {
            "success": True,
            "fact_checks": fact_checks,
            "error": None
        }

    except requests.exceptions.RequestException as error:
        return {
            "success": False,
            "error": f"Google API connection error: {error}",
            "fact_checks": []
        }

    except ValueError:
        return {
            "success": False,
            "error": "Google API returned an invalid response.",
            "fact_checks": []
        }


def retrieve_evidence(claims):

    evidence_results = []

    for claim in claims:

        search_result = search_fact_checks(claim)
        fact_checks = search_result.get("fact_checks", [])

        if not search_result["success"]:
            status = "Evidence search unavailable"
            explanation = search_result["error"]

        elif fact_checks:
            status = "Fact-checks found"
            explanation = (
                f"Found {len(fact_checks)} published fact-check "
                "review(s). Check the original publisher ratings."
            )

        else:
            status = "Insufficient evidence"
            explanation = (
                "No matching published fact-check was found. "
                "This does not mean the claim is false."
            )

        evidence_results.append({
            "claim": claim,
            "fact_checks": fact_checks,
            "supporting_evidence": [],
            "contradicting_evidence": [],
            "status": status,
            "explanation": explanation,
            "search_error": search_result.get("error")
        })

    return evidence_results
