
from sklearn.feature_extraction.text import TfidfVectorizer
import re
from sklearn.feature_extraction.text import CountVectorizer


def extract_concepts(text, num_concepts=20):

    vectorizer = CountVectorizer(
        stop_words="english",
        ngram_range=(1, 3)
    )

    result = vectorizer.fit_transform([text])

    concepts = vectorizer.get_feature_names_out()

    counts = result.toarray()[0]

    concept_scores = sorted(
        zip(concepts, counts),
        key=lambda item: item[1],
        reverse=True
    )

    return concept_scores[:num_concepts]
    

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
  



def extract_relationships(text, concepts):

    text = re.sub(r'\s+', ' ', text)

    sentences = re.split(r'(?<=[.!?])\s+', text)

    relationships = []

    for sentence in sentences:

        found_concepts = []

        for concept, count in concepts:

            pattern = r'(?<!\w)' + re.escape(concept) + r'(?!\w)'

            if re.search(pattern, sentence, re.IGNORECASE):
                found_concepts.append(concept)

        for i in range(len(found_concepts)):

            for j in range(i + 1, len(found_concepts)):

                concept1 = found_concepts[i]
                concept2 = found_concepts[j]

                relationships.append(
                    (concept1, concept2, sentence)
                )

    return relationships
            
