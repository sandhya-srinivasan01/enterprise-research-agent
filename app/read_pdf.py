import pymupdf

pdf_path = "data/documents/main.pdf"
output_path = "data/documents/main.txt"

document = pymupdf.open(pdf_path)

with open(output_path, "w", encoding="utf-8") as output_file:
    for page_number, page in enumerate(document):
        text = page.get_text()

        output_file.write(
            f"\n--- Page {page_number + 1} ---\n\n"
        )
        output_file.write(text)

document.close()

print(f"Text extracted successfully to {output_path}")