"""Your Session Has Expired: The One-Line Version That Hurts.

A program that writes one line, at most 199 characters: the 'your
session has expired, please log in again' notice, made as funny and
as painful as possible.

Entry for the make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

Run it:

    python3 main.py

It writes the notice to /output/entry.txt.
"""

import os

# The notice, honest about the timing: it never expires while you
# browse, only mid-payment, cart full. The sting is the last word —
# the password you just typed will be demanded again, and once is
# never enough for security theatre.
NOTICE = (
    "Your session has expired. For your security, we logged you out "
    "mid-payment, deleted your cart, and will now ask for the "
    "password you just typed. Twice."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    text = NOTICE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"notice must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("notice must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
