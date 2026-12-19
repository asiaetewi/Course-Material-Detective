Course Material Detective

Course Material Detective is a Python project that I am developing to help students understand and organize their course materials.

The idea is to analyze lecture PDFs, extract important keywords and concepts, and find connections between different topics. The goal is to make it easier to explore the main ideas in a lecture instead of reading the whole document every time.

What does the project do?

The project is being developed to:

- Extract text from PDF lecture files.
- Clean and process the extracted text.
- Find important keywords using TF-IDF.
- Extract frequently mentioned concepts.
- Identify possible relationships between concepts.
- Display these relationships in a knowledge graph.

Technologies

- Python
- PyMuPDF
- NLTK
- scikit-learn
- NetworkX
- PyVis

Project Structure

Course-Material-Detective/
│
├── data/
│   └── .gitkeep
│
├── src/
│   ├── pdf_extractor.py
│   ├── text_preprocessing.py
│   └── keyword_extraction.py
│
├── main.py
├── requirements.txt
└── README.md

Current Progress

The project is still under development.

So far, I have worked on PDF text extraction, text preprocessing, keyword extraction, concept extraction, and finding possible relationships between concepts.

I am currently working on improving the extraction results and generating the knowledge graph.

Future Ideas

- Improve the way concepts and relationships are extracted.
- Add support for learning outcomes.
- Make the knowledge graph more useful for exploring lecture topics.
- Improve the overall analysis results.
