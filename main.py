
from src.pdf_extractor import download_pdf, extract_text_from_pdf


url = "https://ocw.mit.edu/courses/6-867-machine-learning-fall-2006/d26f49e758fa83b40c8f22496c857f14_lec1.pdf"
pdf_path = "data/lecture.pdf"

download_pdf(url, pdf_path)

text = extract_text_from_pdf(pdf_path)

print(text)
