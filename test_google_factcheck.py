
from services.evidence_retriever import search_fact_checks

test_claim = (
    "India launched a new satellite to improve weather forecasting"
)

print("\nSearching Google Fact Check database...\n")

result = search_fact_checks(test_claim)

if result["success"]:

    print("API connection successful!")

    if result["fact_checks"]:
        for index, fact in enumerate(result["fact_checks"], start=1):
            print(f"\nFact Check {index}")
            print("Claim:", fact["matched_claim"])
            print("Publisher:", fact["publisher"])
            print("Rating:", fact["rating"])
            print("Review URL:", fact["url"])
    else:
        print("No matching published fact-checks found.")

else:
    print("API Error:", result["error"])
