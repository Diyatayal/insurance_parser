import pdfplumber
import fitz
import pytesseract
from pdf2image import convert_from_path
from PIL import Image


class TextExtractor:

    def from_pdf_plumber(self, file_path):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text


    def from_pymupdf(self, file_path):
        text = ""
        doc = fitz.open(file_path)
        for page in doc:
            text += page.get_text()
        return text


    def from_ocr(self, file_path):
        text = ""

        if file_path.lower().endswith(".pdf"):
            images = convert_from_path(file_path)
            for img in images:
                text += pytesseract.image_to_string(img)
        else:
            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)

        return text


    def extract(self, file_path):
        text = self.from_pdf_plumber(file_path)

        if len(text.strip()) < 100:
            text = self.from_pymupdf(file_path)

        if len(text.strip()) < 100:
            text = self.from_ocr(file_path)

        return text
