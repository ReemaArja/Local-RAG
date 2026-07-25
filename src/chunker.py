def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:

    text = text.replace("\r\n", "\n").strip()

    chunks = []

    start = 0
    length = len(text)

    while start < length:

        end = min(start + chunk_size, length)

        if end < length:

            last_period = text.rfind(".", start, end)
            last_newline = text.rfind("\n", start, end)

            split = max(last_period, last_newline)

            # لا نقسم قريبًا جدًا من البداية
            if split > start + chunk_size // 2:
                end = split + 1

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == length:
            break

        start = end - overlap

    return chunks