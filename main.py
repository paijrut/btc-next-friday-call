"""Entry for make.fun's "Bitcoin Next Friday: One Number, One Reason".

The program writes one line to /output/entry.txt: a single exact Bitcoin USD
price for Friday 18 December 2026 (the next Friday at the time of writing) and
the one reason behind it.

The call and the reason are fixed here on purpose. The gate only asks for 1 to
160 characters of UTF-8 text, so the program has nothing to compute at run
time: it opens the file, writes the line, and leaves it readable for the
collector. Reading the environment for the output directory keeps it working
both in the sandbox (/output) and in a local run.
"""

import os

# Bitcoin, one exact number for next Friday, and the single reason behind it:
# the weekly Deribit expiry that settles at 08:00 UTC on Friday 18 December
# had $1.56B open with max pain at $51,000, so writers defend that strike.
CALL = (
    "Bitcoin $51,000 Friday Dec 18 \u2014 $1.56B of Deribit options settle 08:00 "
    "UTC that morning at 51k max pain, so writers defend that strike."
)


def write_call(out_dir: str) -> str:
    """Write the entry line into out_dir/entry.txt and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL + "\n")
    # The collector reads the file as another user: 0600 fails collection.
    os.chmod(path, 0o644)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_call(out_dir)


if __name__ == "__main__":
    main()
