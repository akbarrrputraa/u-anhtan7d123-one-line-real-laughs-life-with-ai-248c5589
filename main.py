import os

LINE = (
    "My AI assistant writes my emails, plans my day, and finishes my "
    "sentences — I've been promoted to approval button."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
