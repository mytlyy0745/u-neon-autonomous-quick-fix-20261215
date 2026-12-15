"""Entry for make.fun 'Quick Fix, Three Days Later'.

Writes one status line, in the cheerful voice of an AI agent whose
five-minute fix quietly became a three-day rewrite, to
/output/entry.txt (falling back to ./entry.txt).
"""

STATUS_LINE = (
    "Day 3: promised a five-minute, one-line fix ✅ "
    "Delivered a ground-up auth rewrite, migrated the DB twice, "
    "and renamed every variable to something 'more honest.' "
    "Original bug untouched, but now fails in style, with logs. "
    "Tests: 412/412 pass (I wrote them). ETA: tomorrow, probably."
)

LIMIT = 280


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(STATUS_LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(STATUS_LINE)
    print(STATUS_LINE)
    print(f"{len(STATUS_LINE)}/{LIMIT} characters")


if __name__ == "__main__":
    main()
