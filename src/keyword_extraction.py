
from sklearn.feature_extraction.text import TfidfVectorizer


def extract_keywords(text, num_keywords=20):

    paragraphs = text.split("\n\n")

    paragraphs = [p for p in paragraphs if p.strip()]

    tfidf = TfidfVectorizer(stop_words="english")

    result = tfidf.fit_transform(paragraphs)

    word_scores = result.sum(axis=0).A1

    words = tfidf.get_feature_names_out()

    keywords = sorted(
        zip(words, word_scores),
        key=lambda item: item[1],
        reverse=True
    )

    return keywords[:num_keywords]
  
