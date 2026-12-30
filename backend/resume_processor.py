import fitz

def extract_resume_text(file_path):
    document = fitz.open(file_path)

    resume_text = ""

    for page in document:
        resume_text += page.get_text()

    document.close()

    return resume_text