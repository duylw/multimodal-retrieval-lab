"""BM25 lexical search over pre-written image captions."""
from __future__ import annotations
import math, re, unicodedata

# Fixed English paraphrases for the Florence-caption retrieval path.
SYNONYM_MAP = {
    "beverage": ["drink"],
    "drink": ["beverage"],
    "sandwich": ["baguette", "filled roll"],
    "burger": ["hamburger"],
    "bread": ["bun"],
    "noodles": ["noodle", "ramen"],
    "pho": ["noodle soup"],
    "bitter melon": ["bitter gourd"],
    "crispy": ["crunchy"],
    "fried": ["deep fried"],
    "cold": ["iced", "chilled"],
    "coffee": ["espresso", "latte", "cappuccino"],
    "rice cakes": ["rice rolls", "rice pancakes"],
    "rolls": ["spring rolls", "rice rolls"],
    "fish sauce": ["dipping sauce"],
    "milk tea": ["bubble tea", "boba", "pearl milk tea"],
    "tapioca pearls": ["boba", "black pearls"],
}

def tokenize(text: str) -> list[str]:
    # Keep Unicode letters and add adjacent-word features so phrases such
    # as "green drink" and "milk tea" remain useful without another tokenizer dependency.
    words = re.findall(r"[\wÀ-ỹ]+", unicodedata.normalize("NFC", text.lower()), flags=re.UNICODE)
    return words + [f"{a}_{b}" for a, b in zip(words, words[1:])]

class BM25:
    def __init__(self, documents: list[list[str]], k1: float = 1.5, b: float = .75):
        self.documents, self.k1, self.b = documents, k1, b
        self.avgdl = sum(map(len, documents)) / max(1, len(documents))
        self.df: dict[str, int] = {}
        for doc in documents:
            for term in set(doc): self.df[term] = self.df.get(term, 0) + 1
    def scores(self, query: list[str]) -> list[float]:
        n = len(self.documents); out = []
        for doc in self.documents:
            freq = {}
            for t in doc: freq[t] = freq.get(t, 0) + 1
            score = 0.0
            for t in query:
                if t not in freq: continue
                idf = math.log(1 + (n - self.df[t] + .5) / (self.df[t] + .5))
                tf = freq[t]
                score += idf * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * len(doc) / max(self.avgdl, 1)))
            out.append(score)
        return out

def expand_query(query: str) -> list[str]:
    """Add fixed English paraphrases while preserving the original query terms."""
    terms = tokenize(query)
    lowered = query.lower()
    for phrase, alternatives in SYNONYM_MAP.items():
        if phrase in lowered:
            for alternative in alternatives:
                terms.extend(tokenize(alternative))
    return list(dict.fromkeys(terms))


def search_bm25_captions(query: str, captions_by_id: dict[str, str], top_k: int = 5,
                         expand_synonyms: bool = False):
    """Rank an image_id -> caption corpus, optionally expanding English query terms."""
    ids = sorted(captions_by_id)
    if not ids: return []
    model = BM25([tokenize(captions_by_id[iid]) for iid in ids])
    query_terms = expand_query(query) if expand_synonyms else tokenize(query)
    scores = model.scores(query_terms)
    order = [i for i in sorted(range(len(ids)), key=lambda i: (-scores[i], ids[i])) if scores[i] > 0][:top_k]
    return [(ids[i], float(scores[i]), captions_by_id[ids[i]]) for i in order]

