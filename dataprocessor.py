import re
import PyPDF2

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s.,?!-]', '', text)
    return text.strip()

def chunk_text(text, chunk_size=300):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

def process_pdf_text(raw_text):
    cleaned = clean_text(raw_text)
    return chunk_text(cleaned)

pdf_path = r"C:\Users\ASUS\OneDrive\Documents\Desktop\FileBot\FileBot\resource\Artificial Intelligence Overview.pdf"

with open(pdf_path, "rb") as f:
    reader = PyPDF2.PdfReader(f)
    raw_text = ""

    for page in reader.pages:
        raw_text += page.extract_text() or ""

chunks = process_pdf_text(raw_text)

print(chunks)