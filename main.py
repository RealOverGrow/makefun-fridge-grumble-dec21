import os

LINE = (
    "2 AM, fourth opening: you ate shredded cheese by the handful, "
    "whispered 'just looking,' so I charged the raccoon with a mortgage rent."
)


def main():
    assert 1 <= len(LINE) <= 139, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
