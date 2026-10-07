import json
from app.chunk_text import split_text, create_chunk_records

def process_document():
    input_path = "data/documents/main.txt"

    with open(input_path, "r", encoding="utf-8") as file:
        research_text = file.read()

    print(f"Document loaded: {input_path}")
    print(f"Total characters: {len(research_text)}")

    chunks = split_text(research_text)
    print(f"Total chunks created: {len(chunks)}")

    records = create_chunk_records(chunks, "main.pdf")
    print(f"Total records created: {len(records)}")

    output_path = "data/documents/chunks.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)

    print(f"Chunks saved to {output_path}")

if __name__ == "__main__":
    process_document()