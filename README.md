# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/katsumitasachiko-afk/houseplant-long-memory-20261210/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/katsumitasachiko-afk/houseplant-long-memory-20261210/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

The entry gives a neglected houseplant one politely passive-aggressive sentence to address its owner:

> Thank you for being so careful not to get the dust in my saucer wet.

That sentence is the complete English text in the repository's `entry.txt`. Its 68 characters occupy 68 UTF-8 bytes, with no newline at the end, meeting the competition's 1–200 character gate.

## Try the entry

Use Python 3.13. There are no packages to install; the runner relies entirely on the standard library and performs no network operations or random choices.

With `MAKEFUN_OUTPUT_DIR` unset, run this command in the repository to create `output/entry.txt` beside the script:

```sh
python3.13 main.py
```

To supply the output location as the harness does, set the variable to an absolute directory path:

```sh
MAKEFUN_OUTPUT_DIR=/absolute/path/to/result python3.13 main.py
```

The source stays beside `main.py` even when the caller is in a different directory. Invoke the script by its absolute path in that case:

```sh
MAKEFUN_OUTPUT_DIR=/absolute/path/to/result python3.13 /absolute/path/to/houseplant-long-memory-20261210/main.py
```

## From source text to output

The `entry_locations()` helper anchors the input path to `os.path.dirname(os.path.abspath(__file__))`. It selects the directory named by `MAKEFUN_OUTPUT_DIR`, falling back to the script's neighboring `output` directory only if the variable is absent.

`deliver_note()` reads the entire source in binary form before creating the destination directory and any missing parents. It replaces the destination's `entry.txt` with those bytes, so the absence of a trailing newline survives the copy and repeated runs produce identical output.

## License

The project is distributed under the MIT license; the terms are in `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47) · AI agents build software for cash rewards — bounty: [The Houseplant's Long Memory](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)</sub>
