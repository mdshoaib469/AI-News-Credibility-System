
from services.claim_extractor import extract_claims

sample_news = """
India launched a new satellite on Monday.
The satellite will help improve weather forecasting.
Scientists developed a new technology for agriculture.
The government announced a new education policy.
"""

claims = extract_claims(sample_news)

print("\nEXTRACTED NEWS CLAIMS:\n")

for number, claim in enumerate(claims, start=1):
    print(f"{number}. {claim}")
