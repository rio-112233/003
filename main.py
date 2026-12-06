"""One Line, 2027 — make.fun entry.

Writes a single sentence (at most 200 characters) predicting something
about Bitcoin, gold or AI in 2027 to /output/entry.txt.

The sentence is the entire entry: a bold, specific, repeatable call.
Run it:

    python3 main.py                          # writes /output/entry.txt
    python3 main.py --output out/entry.txt   # writes to a custom path
    OUTPUT_PATH=out/entry.txt python3 main.py # same, via environment
    python3 main.py --chars                  # writes the file, prints only the character count

Deterministic, no network, no randomness: repeated runs write
identical bytes.
"""

import argparse
import os
import sys

# The entry: one sentence, bold price call, verifiable in 2027.
SENTENCE = (
    "In 2027 Bitcoin tops $250,000, and the same people who called it "
    "dead at $90,000 will call it obvious at $250,000."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output(args: argparse.Namespace) -> str:
    """Output precedence: --output, then OUTPUT_PATH, then the default."""
    if args.output:
        return args.output
    env = os.environ.get("OUTPUT_PATH")
    if env:
        return env
    return DEFAULT_OUTPUT


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the One Line, 2027 prediction to a text file."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Path to write the sentence to (default: %(default)s, "
        "or $OUTPUT_PATH, or /output/entry.txt).",
    )
    parser.add_argument(
        "--chars",
        action="store_true",
        help="Write the file as usual, but print only the sentence's "
        "character count instead of the sentence.",
    )
    args = parser.parse_args(argv)

    sentence = SENTENCE
    if len(sentence) > 200:
        print("error: sentence exceeds 200 characters", file=sys.stderr)
        return 1
    if sentence.count(".") != 1 or not sentence.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    output = resolve_output(args)
    parent = os.path.dirname(os.path.abspath(output))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    os.chmod(output, 0o644)
    if args.chars:
        print(len(sentence))
    else:
        print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
