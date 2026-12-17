
from src.pdf_extractor import download_pdf, extract_text_from_pdf
from src.text_preprocessing import clean_text, remove_stopwords
from src.keyword_extraction import (
    extract_keywords,
    extract_concepts,
    extract_relationships
)

url = "https://ocw.mit.edu/courses/6-867-machine-learning-fall-2006/d26f49e758fa83b40c8f22496c857f14_lec1.pdf"

pdf_path = "data/lecture.pdf"

download_pdf(url, pdf_path)

text = extract_text_from_pdf(pdf_path)

cleaned_text = clean_text(text)

words = remove_stopwords(cleaned_text)

keywords = extract_keywords(cleaned_text)

print("\nImportant keywords:")

for word, score in keywords:
    print(word, score)
print("Original text:")
print(text[:500])

print("\nCleaned text:")
print(cleaned_text[:500])

print("\nWords after removing stopwords:")
print(words[:50])

concepts = extract_concepts(cleaned_text)

print("\nImportant concepts:")

for concept, count in concepts:
    print(concept, count)

relationships = extract_relationships(cleaned_text, concepts)

print("\nConcept relationships:")

for concept1, concept2, sentence in relationships:
    print(concept1, "<->", concept2)
    print("Sentence:", sentence)
    print()


