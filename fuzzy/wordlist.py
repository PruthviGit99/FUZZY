"""Streaming wordlist utilities."""

from collections.abc import Iterator
from pathlib import Path


def iter_wordlist(
    paths: list[Path],
    *,
    deduplicate: bool = True,
) -> Iterator[str]:
    """Yield usable words from multiple wordlists."""

    seen: set[str] = set()

    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(f"Wordlist not found: {path}")

        with path.open("r", encoding="utf-8", errors="replace") as stream:
            for line in stream:
                word = line.strip()

                if not word or word.startswith("#"):
                    continue

                if deduplicate:
                    if word in seen:
                        continue
                    seen.add(word)

                yield word


def iter_extensions(
    words: Iterator[str],
    extensions: list[str],
) -> Iterator[str]:
    """Generate filename candidates from words and extensions."""

    normalized = [
        extension.lstrip(".") for extension in extensions if extension.strip(".")
    ]

    for word in words:
        yield word

        for extension in normalized:
            yield f"{word}.{extension}"


def wordlist_statistics(paths: list[Path]) -> dict[str, int]:
    """Calculate basic wordlist statistics."""

    total = 0
    empty = 0
    comments = 0

    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(str(path))

        with path.open("r", encoding="utf-8", errors="replace") as stream:
            for line in stream:
                total += 1
                value = line.strip()

                if not value:
                    empty += 1
                elif value.startswith("#"):
                    comments += 1

    return {
        "files": len(paths),
        "total_lines": total,
        "empty_lines": empty,
        "comment_lines": comments,
        "usable_lines": total - empty - comments,
    }
