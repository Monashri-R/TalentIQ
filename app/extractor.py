
import os
import shutil
import pymupdf
import pytesseract

from docx import Document
from pathlib import Path
from PIL import Image


# ==========================================
# TESSERACT CONFIGURATION
# ==========================================

tesseract_path = shutil.which("tesseract")

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path
elif os.name == "nt":
    windows_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    if os.path.exists(windows_path):
        pytesseract.pytesseract.tesseract_cmd = windows_path


# ==========================================
# 1. PDF TEXT EXTRACTION + OCR
# ==========================================

def extract_pdf_text(file_path):
    text = []

    with pymupdf.open(file_path) as pdf:
        for page in pdf:
            page_text = page.get_text().strip()

            if not page_text:
                pix = page.get_pixmap(dpi=200)

                image = Image.frombytes(
                    "RGB",
                    [pix.width, pix.height],
                    pix.samples
                )

                page_text = pytesseract.image_to_string(
                    image,
                    lang="eng"
                ).strip()

            text.append(page_text)

    return "\n".join(text).strip()


# ==========================================
# 2. DOCX TEXT EXTRACTION
# ==========================================

def extract_docx_text(file_path):
    document = Document(file_path)
    text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text.append(cell.text)

    return "\n".join(text).strip()


# ==========================================
# 3. IMAGE OCR
# ==========================================

def extract_image_text(file_path):
    image = Image.open(file_path)

    return pytesseract.image_to_string(
        image,
        lang="eng"
    ).strip()


# ==========================================
# 4. MAIN RESUME EXTRACTOR
# ==========================================

def extract_resume_text(file_path):
    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    elif extension == ".docx":
        return extract_docx_text(file_path)

    elif extension in {".jpg", ".jpeg", ".png"}:
        return extract_image_text(file_path)

    else:
        raise ValueError("Unsupported resume format")
