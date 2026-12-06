
def verify_claim(evidence_result):

    fact_checks = evidence_result.get("fact_checks", [])
    supporting = evidence_result.get("supporting_evidence", [])
    contradicting = evidence_result.get("contradicting_evidence", [])

    if evidence_result.get("search_error"):
        status = "Evidence search unavailable"
        explanation = evidence_result["explanation"]

    elif fact_checks:
        status = "Fact-checks found"
        explanation = (
            "Published fact-check articles were found for this claim. "
            "Their individual ratings are displayed below. "
            "These ratings belong to the respective publishers "
            "and should not be treated as an automatic verdict."
        )

    else:
        status = "Insufficient evidence"
        explanation = (
            "No matching published fact-check was found. "
            "This does not establish whether the claim is true or false."
        )

    return {
        "claim": evidence_result.get("claim", ""),
        "status": status,
        "explanation": explanation,
        "fact_checks": fact_checks,
        "supporting_evidence": supporting,
        "contradicting_evidence": contradicting
    }
