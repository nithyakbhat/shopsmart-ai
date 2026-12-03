import re
from pathlib import Path

KB_PATH = Path(__file__).resolve().parent.parent.parent / "knowledge_base" / "shopsmart_faq.md"


def load_chunks():
    """Split the help centre file into one chunk for each '## ' heading.

    Each chunk is a dictionary with an id, the section title and the section text.
    """
    text = KB_PATH.read_text(encoding="utf-8")
    chunks = []
    for section in text.split("\n## ")[1:]:  # the first piece is just the file's title line
        title, _, body = section.partition("\n")
        title = title.strip()
        chunks.append(
            {
                "id": re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-"),
                "title": title,
                "text": body.strip(),
            }
        )
    return chunks


if __name__ == "__main__":
    for chunk in load_chunks():
        print(f"{chunk['id']:<28} {len(chunk['text'].split()):>3} words")
