
import re
import spacy

# Load the English NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    nlp = None


def extract_claims(article_text):
    if not article_text or not article_text.strip():
        return []

    if nlp:
        doc = nlp(article_text)
        sentences = [sent.text.strip() for sent in doc.sents]
    else:
        sentences = re.split(r'(?<=[.!?])\s+', article_text)

    claims = []

    for sentence in sentences:
        sentence = sentence.strip()

        # Ignore very short sentences
        if len(sentence.split()) < 6:
            continue

        # Ignore questions and incomplete sentences
        if sentence.endswith("?"):
            continue

        claims.append(sentence)

    return claims[:10]
