def split_text(text, chunk_size=1000,overlap=200):
	chunks = []
	start = 0

	while start < len(text):
		end = start + chunk_size
		chunk = text[start:end]
		chunks.append(chunk)

		start += chunk_size - overlap

	return chunks

def create_chunk_records(chunks, source):
    records = []

    for chunk_id, chunk in enumerate(chunks):
        record = {
            "chunk_id": chunk_id,
            "text": chunk,
            "source": source
        }

        records.append(record)

    return records
