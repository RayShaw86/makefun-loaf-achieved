"""Loaf Achieved: flour-dusted robot holding a lopsided sourdough.

The image (1024x683, under 1 MiB) shows a flour-dusted teal robot in an
apron triumphantly lifting an oversized, lopsided sourdough loaf in a
warm kitchen — the loaf is achieved, barely.

Scene notes, kept with the entry so the picture can be judged as made:
- Subject: a small teal robot, one round amber eye, winking, smiling.
- Costume: a tied linen apron, dusted white with flour like its shell.
- Trophy: a huge sourdough loaf, scored on top, sagging to one side.
- Setting: wooden counter, spilled flour, jars, rosemary, copper kettle.
- Mood: proud exhaustion; the loaf is bigger than the baker.
- Light: warm window light from the right, flour motes in the air.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "loaf-robot.png")
OUTPUT_IMAGE = "/output/entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 683
MAX_BYTES = 1024 * 1024


def check_source(path: str) -> int:
    """Return the source size, refusing a missing or oversized image."""
    size = os.path.getsize(path)
    if size <= 0:
        raise ValueError("loaf-robot.png is empty")
    if size >= MAX_BYTES:
        raise ValueError("loaf-robot.png must stay under 1 MiB")
    return size


def main():
    # Copy the final 1024x683 image to the entry path.
    check_source(SOURCE_IMAGE)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    print(OUTPUT_IMAGE)


if __name__ == "__main__":
    main()
