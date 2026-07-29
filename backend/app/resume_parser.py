from pypdf import PdfReader
import io

def extract_text(file_bytes, filename):
    if filename.endswith('.pdf'):
        pdf = PdfReader(io.BytesIO(file_bytes))
        return '\n'.join(page.extract_text() or '' for page in pdf.pages)
    return 'Unsupported file format'
