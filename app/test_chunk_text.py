from app.chunk_text import split_text, create_chunk_records

with open("data/documents/main.txt", "r", encoding="utf-8") as file:
    research_text = file.read()

chunks = split_text(research_text)

print(f"Total characters: {len(research_text)}")
print(f"Total chunks: {len(chunks)}")

print("\nFirst chunk preview:\n")
print(chunks[0][:500])

records = create_chunk_records(chunks, "main.pdf")

print(f"\nTotal records: {len(records)}")
print("\nFirst record:")
print(records[0])