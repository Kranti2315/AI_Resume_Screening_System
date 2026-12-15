import re
from io import BytesIO
from PyPDF2 import PdfReader
from docx import Document

def extract_text(file):

    filename = file.name.lower()

    try:
        if filename.endswith(".pdf"):
            pdf = PdfReader(BytesIO(file.getvalue()))

            text = ""

            for page in pdf.pages:
                text += page.extract_text() or ""

            return text

        elif filename.endswith(".docx"):
            document = Document(BytesIO(file.getvalue()))

            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

            return text

        elif filename.endswith(".txt"):
            return file.getvalue().decode(
                "utf-8", errors="ignore"
            )

        else:
            return ""

    except Exception as error:
        print("Resume extraction error:", error)
        return ""

def extract_email(text):

    pattern = r'[\w.+-]+@[\w-]+\.[\w.-]+'

    emails = re.findall(pattern, text)

    return emails[0] if emails else "Not Found"

def extract_name(text, filename):

    # Try to identify a name from the first few lines.
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    for line in lines[:8]:

        line = re.sub(
            r'[^A-Za-z .-]',
            '',
            line
        ).strip()

        if (
            2 <= len(line.split()) <= 4
            and len(line) < 45
            and not re.search(
                r'resume|curriculum|email|phone|profile',
                line,
                re.IGNORECASE
            )
        ):
            return line

    # Use filename if name is not detected.
    return filename.rsplit(".", 1)[0].replace("_", " ").replace("-", " ").title()