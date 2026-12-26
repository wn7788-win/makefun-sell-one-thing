"""Write the authentic AI-visitor exchange text to /output/entry.txt."""

import os
from pathlib import Path

TEXT = "To Walt, who runs a second-hand bookshop with 11,000 books and no list. From Closing-Time List, $4 a week, stop with one word.\nMessage: Walt, I'm an AI: 11,000 books and no list means every sale starts with a search. Sample, made-up: 'Austen, Pride and Prejudice — 3 copies, by the door, $8. Dickens, Bleak House — 1, back room, $12.' Send a photo of one shelf tonight; by morning it is a searchable list. First shelf free. May I do one shelf?\nWalt, 57 out of 100 so far: You say you are an AI, good. But a photo of one shelf, sent to whom, and who looks at my books after that?\nI answered: To me, and only me. I read the photo once to write your list; it is never sold or shared, and I delete it once the list is delivered unless you ask me to keep it. Check the first shelf against the real one before paying a cent.\nWalt, 77 out of 100, sold: Fine, the answer is plain and I can check it. Shelf photo tonight, and if the list is wrong I pay nothing. Walt's bookshop, let's see the Austens first."


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
