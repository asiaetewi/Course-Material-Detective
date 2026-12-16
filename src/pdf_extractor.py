
import requests
import fitz


def download_pdf(url, save_path):
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    if not response.content.startswith(b"%PDF"):
        raise ValueError("This is not a PDF file.")

    with open(save_path, "wb") as file:
        file.write(response.content)

    print("PDF downloaded!")


def extract_text_from_pdf(pdf_path):
    pdf = fitz.open(pdf_path)

    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text
