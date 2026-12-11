
def build_context(retrieved_chunks: list[dict]) -> str:
    """
    Combine retrieved document chunks into one context.
    """
    if not retrieved_chunks:
        return "No relevant information was found."

    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        filename = chunk["metadata"].get("filename", "Unknown file")
        chunk_text = chunk["text"]

        context_parts.append(
            f"""
[Source {index}]
Filename: {filename}

Content:
{chunk_text}
"""
        )

    return "\n".join(context_parts)
