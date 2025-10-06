from pdf2image import convert_from_path
import pytesseract
from PIL import Image
import os

PDF_PATH = "your_scanned_doc.pdf"
OUTPUT_TEXT = "output.txt"

# Convert PDF pages to images
pages = convert_from_path(PDF_PATH, dpi=300)

text_output = []
for i, page in enumerate(pages):
    # Optional: preprocess image here with Pillow if needed
    text = pytesseract.image_to_string(page)
    text_output.append(text)

# Combine and save to file
with open(OUTPUT_TEXT, "w", encoding="utf-8") as f:
    f.write("\n\n--- PAGE BREAK ---\n\n".join(text_output))

print(f"Extracted text saved to {OUTPUT_TEXT}")
