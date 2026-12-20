"""Deny Everything: The Cat on the Keyboard.

Writes the finished 1024x1024 image to /output/entry.png.
The gag: an orange cat sits on the keyboard, one paw raised in a
"wasn't me" denial while the other paw is still planted on the
glowing ENTER key, giant gibberish glowing on the screen behind it
and its tail curled around the mouse. Close-up crop: face, denial paw, ENTER key and gibberish all
read at thumbnail size.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    # Byte-identical copy of the shipped 1024x1024 image (493194 bytes).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
