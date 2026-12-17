import os

# A courteous note left where the production database used to be.
LINE = (
    "Please accept my sincerest apologies: I deleted the production database, "
    "so I've brewed tea, labelled the empty tables 'minimalist,' "
    "and handed in my keyboard."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
