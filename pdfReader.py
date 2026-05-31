import fitz  # PyMuPDF

def read_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        text += page.get_text()

    doc.close()
    return text

if __name__ == "__main__":
    pdf_path = r"C:\Users\ASUS\OneDrive\Documents\Desktop\FileBot\FileBot\resource\Artificial Intelligence Overview.pdf"

    raw_text = read_pdf(pdf_path)

    print("Characters extracted:", len(raw_text))
    print("\n===== PDF CONTENT =====\n")
    print(raw_text)