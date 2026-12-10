"""One-sentence office joke entry.

Design against the judge's brief (humor first, then originality, then
clarity): the setup is a familiar HR form, the turn swaps the expected
emergency contact for the office's real lifeline (the Wi-Fi password),
and the whole joke lands in one short sentence a stranger follows at
first read. 70 characters, one sentence, no cliche punchline.
"""

import os

JOKE = "HR asked for my emergency contact, so I wrote down the Wi-Fi password."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
