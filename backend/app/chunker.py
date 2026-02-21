import re
from typing import List, Dict

MIN_WORDS = 12
MAX_WORDS = 150


def split_by_headings(text: str) -> List[Dict]:

    pattern = r"^(#{1,6})\s+(.*?)\s*$"
    matches = list(re.finditer(pattern, text, re.MULTILINE))

    if not matches:
        return [{
            "level": 0,
            "section": "Full document",
            "content": text.strip(),
            "word_count": len(text.strip().split())
        }]

    chunks = []
    heading_stack = []

    # --------- BUILD INITIAL HIERARCHICAL CHUNKS ---------
    for i, match in enumerate(matches):
        level = len(match.group(1))
        title = match.group(2).strip()

        # Maintain heading hierarchy
        while heading_stack and level <= heading_stack[-1][0]:
            heading_stack.pop()

        heading_stack.append((level, title))

        full_path = " > ".join([h[1] for h in heading_stack])

        start = match.end()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        content = text[start:end].strip()

        # --------- BULLET → SENTENCE ENRICHMENT ---------
        lines = content.split("\n")
        bullet_items = []

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("-"):
                bullet_items.append(stripped.lstrip("- ").strip())

        if bullet_items:
            sentence = ", ".join(bullet_items)
            content = f"The items listed are: {sentence}."

        full_text = f"{full_path}\n{content}".strip()

        chunks.append({
            "level": level,
            "section": full_path,
            "content": full_text,
            "word_count": len(full_text.split())
        })

    # --------- MERGE SMALL CHUNKS ---------
    i = 1
    while i < len(chunks):
        if chunks[i]["word_count"] < MIN_WORDS:
            chunks[i - 1]["content"] += "\n" + chunks[i]["content"]
            chunks[i - 1]["word_count"] = len(chunks[i - 1]["content"].split())
            chunks.pop(i)
        else:
            i += 1

    # --------- SPLIT LARGE CHUNKS ---------
    final_chunks = []

    for chunk in chunks:
        words = chunk["content"].split()

        if len(words) <= MAX_WORDS:
            final_chunks.append(chunk)
        else:
            for i in range(0, len(words), MAX_WORDS):
                sub_content = " ".join(words[i:i + MAX_WORDS])

                final_chunks.append({
                    "level": chunk["level"],
                    "section": chunk["section"],
                    "content": sub_content,
                    "word_count": len(sub_content.split())
                })

    return final_chunks