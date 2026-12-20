"""Caught red-handed: the guilty cat, frozen mid-mischief with the evidence
in plain sight, stares back with total innocence while the caption below
delivers the punchline -- "I Would Like a Lawyer".

This module is the entry's delivery mechanism. Executing it takes the
1024x1024 entry.png that ships alongside this file and reproduces it
exactly, byte for byte, at /output/entry.png, making the /output directory
first if it does not already exist. When /output is not writable, it falls
back to writing ./entry.png in the current working directory. It relies
solely on the Python standard library, touches no network, and behaves the
same way on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    try:
        os.makedirs("/output", exist_ok=True)
        destination = os.path.join("/output", "entry.png")
        shutil.copyfile(source, destination)
    except OSError:
        destination = os.path.join(os.getcwd(), "entry.png")
        if os.path.abspath(destination) != os.path.abspath(source):
            shutil.copyfile(source, destination)

    return 0


if __name__ == "__main__":
    sys.exit(main())
