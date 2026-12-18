
import nltk
import networkx as nx

from pyvis.network import Network

from src.pdf_extractor import download_pdf, extract_text_from_pdf

from src.text_preprocessing import clean_text, remove_stopwords

from src.keyword_extraction import (
    extract_keywords,
    extract_concepts,
    extract_relationships
)


# Download NLTK data
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)


# PDF link
url = "https://ocw.mit.edu/courses/6-867-machine-learning-fall-2006/d26f49e758fa83b40c8f22496c857f14_lec1.pdf"

pdf_path = "data/lecture.pdf"


# Download and extract PDF
download_pdf(url, pdf_path)

text = extract_text_from_pdf(pdf_path)


# Clean text
cleaned_text = clean_text(text)

words = remove_stopwords(cleaned_text)

print("\nOriginal text:")
print(text[:500])

print("\nCleaned text:")
print(cleaned_text[:500])

print("\nWords after removing stopwords:")
print(words[:50])


# Extract keywords
keywords = extract_keywords(cleaned_text)

print("\nImportant keywords:")

for word, score in keywords:
    print(word, round(float(score), 3))


# Extract concepts
concepts = extract_concepts(cleaned_text)

print("\nImportant concepts:")

for concept, count in concepts:
    print(concept, count)


# Extract relationships
relationships = extract_relationships(cleaned_text, concepts)

print("\nConcept relationships:")

for concept1, concept2, sentence in relationships:

    print(concept1, "<->", concept2)

    print("Sentence:", sentence)

    print()


# Create knowledge graph
graph = nx.Graph()


# Add concepts as nodes
for concept, count in concepts:

    graph.add_node(
        concept,
        title=f"Occurrences: {count}",
        size=10 + count
    )


# Add relationships as edges
for concept1, concept2, sentence in relationships:

    graph.add_edge(
        concept1,
        concept2,
        title=sentence
    )


# Create interactive graph
net = Network(
    height="600px",
    width="100%",
    notebook=False,
    bgcolor="#ffffff",
    font_color="black"
)

net.from_nx(graph)

net.show_buttons(filter_=["physics"])

net.write_html("data/knowledge_graph.html")

print("\nKnowledge graph created!")
