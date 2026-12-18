
import fitz
import os


def extract_text_from_pdf(pdf_path):

    text = ""

    try:
        with fitz.open(pdf_path) as document:

            for page in document:
                text += page.get_text() + "\n"

        return text.strip()

    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""


def extract_all_resumes(folder_path):

    resumes = {}

    if not os.path.exists(folder_path):
        print("Uploads folder not found!")
        return resumes

    for filename in sorted(os.listdir(folder_path)):

        if filename.lower().endswith(".pdf"):

            pdf_path = os.path.join(folder_path, filename)

            print(f"Reading: {filename}")

            text = extract_text_from_pdf(pdf_path)

            if text:
                resumes[filename] = text
            else:
                print(f"Warning: No readable text in {filename}")

    return resumes
