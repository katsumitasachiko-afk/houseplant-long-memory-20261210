# The Houseplant's Long Memory

[![houseplant-long-memory-20261210](https://img.shields.io/badge/repository-houseplant--long--memory--20261210-2e7d32)](https://github.com/katsumitasachiko-afk/houseplant-long-memory-20261210)

A single courteous, passive-aggressive note from a neglected houseplant to its owner:

> Thank you for being so careful not to get the dust in my saucer wet.

The root `entry.txt` contains exactly this English line: 68 characters and 68 UTF-8 bytes, without a trailing newline. It satisfies the competition's 1–200 character gate.

## How it works

`main.py` locates the source `entry.txt` using `os.path.dirname(os.path.abspath(__file__))`, so it works from any working directory. It reads the source as bytes, creates the output directory if needed, and writes the same bytes to `entry.txt` there.

The harness supplies an absolute output directory through `MAKEFUN_OUTPUT_DIR`. When that variable is unset, the program uses an `output` directory beside `main.py` for local testing. Repeated runs overwrite the output with identical content.

The program uses Python 3.13 and only the standard library. It needs no dependencies, network access, or randomness.

## Run locally

From the repository directory:

```sh
python3.13 main.py
```

This writes `output/entry.txt`. To choose an absolute output directory:

```sh
MAKEFUN_OUTPUT_DIR=/absolute/path/to/output python3.13 main.py
```

To run from another working directory, give Python the absolute path to `main.py`:

```sh
MAKEFUN_OUTPUT_DIR=/absolute/path/to/output python3.13 /absolute/path/to/houseplant-long-memory-20261210/main.py
```

## License

MIT; see `LICENSE`.
