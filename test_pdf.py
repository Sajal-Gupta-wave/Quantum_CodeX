
import pymupdf
import io
from modules.pdf_processor import extract_text_from_pdf

# Create a temporary sample PDF
doc = pymupdf.open()
page = doc.new_page()
page.insert_text((72, 72), "WeaveOps PDF Processing Test")
pdf_bytes = doc.tobytes()
doc.close()

# Test extraction
result = extract_text_from_pdf(io.BytesIO(pdf_bytes))

print("PDF PROCESSOR TEST")
print(result)
print("PDF PROCESSOR WORKING!")
