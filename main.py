"""Write the houseplant's note to the Make Fun output directory."""

import os


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, "entry.txt")
    with open(source_path, "rb") as source:
        entry = source.read()

    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.path.join(script_dir, "output")
    )
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as output:
        output.write(entry)


if __name__ == "__main__":
    main()
