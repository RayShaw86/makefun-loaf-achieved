"""Loaf Achieved: flour-dusted robot holding a lopsided sourdough.

The image (1024x683, under 1 MiB) shows a flour-dusted teal robot in an
apron triumphantly lifting an oversized, lopsided sourdough loaf in a
warm kitchen — the loaf is achieved, barely.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "loaf-robot.png")
OUTPUT_IMAGE = "/output/entry.png"


def main():
    # Copy the final 1024x683 image to the entry path.
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    print(OUTPUT_IMAGE)


if __name__ == "__main__":
    main()
