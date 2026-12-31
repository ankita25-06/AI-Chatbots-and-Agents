import json
import re
import sys

PATTERN = re.compile(
    r"^(?:(?i:action)\s*:\s*)?"
    r"(?P<owner>[A-Z][a-z]+) (?:will|should|needs to|to) "
    r"(?P<task>.+?)"
    r"(?: by (?P<due>tomorrow|next week|Monday|Tuesday|Wednesday|"
    r"Thursday|Friday|Saturday|Sunday|\d{4}-\d{2}-\d{2}))?"
    r"\.?$"
)
NOT_NAMES = {"We", "They", "It", "This", "That", "He", "She"}


def extract(notes: str) -> list[dict]:
    if not isinstance(notes, str) or not notes.strip():
        raise ValueError("Meeting notes must be non-empty text")
    items = []
    for line in notes.splitlines():
        match = PATTERN.match(line.strip().lstrip("-* "))
        if match and match["owner"] not in NOT_NAMES:
            items.append(match.groupdict())
    return items

CUES = re.compile(
    r"\b(will|should|must|needs? to|going to|can you|please|let's)\b|['’]ll\b",
    re.IGNORECASE,
)

def needs_review(notes: str) -> list[str]:
    """Lines that may be tasks but don't fit the pattern."""
    found = []
    for line in notes.splitlines():
        text = line.strip().lstrip("-* ")
        if CUES.search(text) and not extract_line(text):
            found.append(text)
    return found


def extract_line(text: str) -> bool:
    match = PATTERN.match(text)
    return bool(match) and match["owner"] not in NOT_NAMES


def run(message: str) -> str:
    result = {"action_items": extract(message), "needs_review": needs_review(message)}
    return json.dumps(result, indent=2)

if __name__ == "__main__":
    print(run(sys.stdin.read()))