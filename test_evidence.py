
from services.evidence_retriever import retrieve_evidence

sample_claims = [
    "India launched a new satellite on Monday.",
    "Scientists developed a new technology for agriculture."
]

results = retrieve_evidence(sample_claims)

for item in results:
    print("\nCLAIM:", item["claim"])
    print("STATUS:", item["status"])
    print("EXPLANATION:", item["explanation"])
