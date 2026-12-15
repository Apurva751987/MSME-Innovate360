"""Local TF-IDF evidence matching. Suggests topics, never verifies or scores evidence."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .framework import ITEMS
MODEL=TfidfVectorizer(ngram_range=(1,2),stop_words="english",sublinear_tf=True)
CORPUS=[f"{i['title']} {i['question']} {i['evidence']}" for i in ITEMS]
MATRIX=MODEL.fit_transform(CORPUS)
THRESHOLD=.075

def match(text,limit=3):
    scores=cosine_similarity(MODEL.transform([text]),MATRIX)[0]
    order=sorted(range(len(scores)),key=lambda n:(-scores[n],ITEMS[n]["id"]))
    return [{"id":ITEMS[n]["id"],"title":ITEMS[n]["title"],"relevance":round(float(scores[n]),4),"evidence_expected":ITEMS[n]["evidence"]} for n in order[:limit] if scores[n]>=THRESHOLD]
