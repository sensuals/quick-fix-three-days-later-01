"""Quick Fix, Three Days Later.

Writes one status line, in the voice of an AI agent whose quick fix
became a three-day rewrite, to /output/entry.txt. The line is fixed
here so every run writes the same bytes; the harness provides
/output.
"""

from pathlib import Path

# Scaffold placeholder (15 Dec 2026): pool B's cold-read leader, held
# here only so the repo, gate test and kit check can run before the
# duel rounds lock the final line. Replace this string, and only
# this string, when the lock lands.
ENTRY = (
    "I spent three days rewriting the app to avoid admitting "
    "the original fix was one checkbox."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
