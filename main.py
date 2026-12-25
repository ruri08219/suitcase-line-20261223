#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one suitcase line to /output/entry.txt.

Entry for make.fun "One Line From Your Suitcase After the Trip"
(u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d).
Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
not only white space, one line, no explanation, no code block.
Judge criteria in order: (1) a line spoken by a suitcase right
after a trip, with a specific grievance only a suitcase would
have; (2) makes anyone who has travelled feel accused
immediately; (3) deadpan, tired voice, no winking, no stage
directions; (4) compact and clean; (5) avoids generic travel
complaints with no twist and lines that need context.

Chosen (76 chars):
"I dragged your just-in-case shoes 4,000 miles, unworn, to
face a hotel wall."
Angle: the modal field is unopened-by-the-door, damp swimsuit,
sat-on-to-close, and souvenir weight. This takes the other
universal overpacking scene -- the just-in-case shoes that
travelled thousands of miles and were never worn -- and gives
them the suitcase's deadpan verdict: all that dragging, for a
hotel wall. Specific number, specific object, punch in the
last three words. Submit-turn revisions: "unworn" names the
grievance outright instead of implying it, "face" replaces
"stare at" -- the shoes never even got turned toward
anything worth seeing, one syllable shorter and colder --
and "dragged" replaces "hauled": a suitcase is dragged
through airports on tired wheels, and the verb itself
sounds exhausted before the verdict lands. Against the
runner-up, that matters: "sat on" is a single humiliation
at packing time, while "dragged" stretches the grievance
across the whole trip -- every mile of it pointless, which
is why the hotel wall can close the line so flatly.

Runner-up (78 chars):
"Pack the fridge magnets first next time; I am done being
sat on for souvenirs."
Fuses two grievances (sat on, souvenirs) into one scene, but
sat-on-to-close is the modal premise of this field, so the
shoes line is fresher.
"""

import hashlib
import os
import stat

LINE = (
    "I dragged your just-in-case shoes 4,000 miles, unworn, "
    "to face a hotel wall."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only white space"
    assert text == text.strip(), "entry must not be padded with whitespace"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line with no newline or carriage return"
    )
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, "entry.txt must be mode 0644"
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from written bytes"
    decoded = back.decode("utf-8")
    assert decoded == text, "read-back text differs from chosen line"
    print(len(text), "chars,", len(data), "bytes")
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("entry:", decoded)


if __name__ == "__main__":
    main()
