"""Wordlist tests."""

from fuzzy.wordlist import iter_extensions, iter_wordlist


def test_wordlist_processing(tmp_path):
    path = tmp_path / "words.txt"
    path.write_text(
        "# comment\nadmin\n\nlogin\nadmin\n",
        encoding="utf-8",
    )

    assert list(iter_wordlist([path])) == ["admin", "login"]


def test_wordlist_without_deduplication(tmp_path):
    path = tmp_path / "words.txt"
    path.write_text("admin\nadmin\n", encoding="utf-8")

    assert list(iter_wordlist([path], deduplicate=False)) == ["admin", "admin"]


def test_extension_generation():
    words = iter(["admin", "config"])

    assert list(iter_extensions(words, ["php", ".html"])) == [
        "admin",
        "admin.php",
        "admin.html",
        "config",
        "config.php",
        "config.html",
    ]
