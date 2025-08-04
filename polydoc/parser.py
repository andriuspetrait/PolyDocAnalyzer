import os
import docx
import PyPDF2
import markdown

def parse_txt(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def parse_pdf(path):
    with open(path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        return "\n".join(page.extract_text() or '' for page in reader.pages)

def parse_docx(path):
    doc = docx.Document(path)
    return "\n".join(p.text for p in doc.paragraphs)

def parse_md(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
        return markdown.markdown(text)