"""Deny Everything: The Cat on the Keyboard.

The bundled artwork is a 1024x1024 JPEG of a cat sitting on a
keyboard, paws up, denying every keystroke on the screen.
This program copies that artwork to /output/entry.png, the
path the bounty gate reads (PNG or JPEG, at most 1 MiB).
The cat maintains its innocence throughout, despite the evidence.
"""

import os
import shutil


def artwork_path():
    beside_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    if os.path.exists(beside_script):
        return beside_script
    if os.path.exists("entry.jpg"):
        return "entry.jpg"
    raise FileNotFoundError("entry.jpg must sit beside main.py")


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(artwork_path(), "/output/entry.png")


if __name__ == "__main__":
    main()
