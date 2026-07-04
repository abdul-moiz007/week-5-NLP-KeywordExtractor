import spacy
from src.preprocess import clean_text

nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):
    cleaned_tokens = clean_text(text)
    doc = nlp(" ".join(cleaned_tokens))
    keywords = [token.text for token in doc if token.pos_ in ["NOUN", "PROPN", "ADJ"]]
    return keywords