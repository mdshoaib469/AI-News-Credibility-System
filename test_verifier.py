
from services.claim_verifier import verify_claim

test_cases = [
    {
        "claim": "India launched a satellite.",
        "supporting_evidence": ["A reliable report confirms the launch."],
        "contradicting_evidence": []
    },
    {
        "claim": "The event happened yesterday.",
        "supporting_evidence": [],
        "contradicting_evidence": ["A report states it happened last week."]
    },
    {
        "claim": "The new policy is successful.",
        "supporting_evidence": ["One report supports the policy."],
        "contradicting_evidence": ["Another report criticizes its results."]
    },
    {
        "claim": "A new discovery was announced.",
        "supporting_evidence": [],
        "contradicting_evidence": []
    }
]

for case in test_cases:
    result = verify_claim(case)

    print("\nCLAIM:", result["claim"])
    print("STATUS:", result["status"])
    print("EXPLANATION:", result["explanation"])
