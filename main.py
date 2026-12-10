#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes one line (the sentence Vins's mom repeats most often) to
/output/entry.txt. Pure stdlib, no network, no input files.
"""

import os

# Chosen from 5+ drafts: the phone-call / dinner-table opener ("Sudah makan
# belum?") plus one exact detail no generic mom line has — sayur lodeh,
# cooked at home, against jajan di luar. That concrete dish and moment
# are what make the line sound like one specific mom, not any mom.
LINE = "Sudah makan belum? Ibu sudah masak sayur lodeh, pulang cepat, jangan jajan di luar terus."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
