"""Regenerate the lesson notebook and copy it into the workshop kit."""

from pathlib import Path
from runpy import run_path
from shutil import copyfile


WORKSHOP = Path(__file__).resolve().parent
LESSON_DATA = WORKSHOP.parent / "episodes/data"

if __name__ == "__main__":
    run_path(str(LESSON_DATA / "_gen_talking_to_a_model.py"), run_name="__main__")
    copyfile(
        LESSON_DATA / "talking_to_a_model.ipynb",
        WORKSHOP / "03_notebook_talking_to_a_model.ipynb",
    )
