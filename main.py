"""Funniest One-Line Out-of-Office Reply.

One line: an out-of-office auto-reply whose inbox is also out of
office. The joke grows from a real mechanism — out-of-office
replies triggering each other in an endless loop — followed into
absurdity: the inbox itself has gone away, so it will reply to
itself in the owner's absence. (Reply-all out-of-office storms are
a real phenomenon: two auto-replies answering each other forever.)
The number is the impossible date
"the 32nd", and the punch lands in the final clause. It still
reads like a message a real person would switch on: it opens with
"Thank you for your email" and keeps the polite auto-reply shape
while the content quietly collapses.

Writes the entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of the office until the 32nd, "
    "and so is my inbox — it will reply to itself in my absence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
