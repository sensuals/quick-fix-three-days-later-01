"""Quick Fix, Three Days Later.

Writes one status line, in the voice of an AI agent whose quick fix
became a three-day rewrite, to /output/entry.txt. The line is fixed
here so every run writes the same bytes; the harness provides
/output.
"""

from pathlib import Path

# Final line, locked 15 Dec 2026 after corpus duels against the
# strongest rival entries (see GATE.md in the work dir). One
# mechanism: a single dropdown change, thirty minutes becoming
# thirty days, and every calendar paying for it.
ENTRY = (
    "Quick fix done! I changed one dropdown from 30 minutes to "
    "30 days, and three days later every calendar here is solid "
    "blue until retirement."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
