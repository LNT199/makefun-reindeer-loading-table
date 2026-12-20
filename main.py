"""Publish the sleeping reindeer picture for judging.

The entry image lives next to this script as entry.jpg. Running the
program copies its bytes to /output/entry.png so the judging harness
can pick the picture up from a predictable location.
"""

import os
import shutil


def entry_image_path():
    """Return the path of entry.jpg sitting beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def publish_entry(source_path, output_dir="/output"):
    """Copy the entry image into the output directory.

    Returns the destination path, or None when the output directory
    is unavailable on this machine.
    """
    destination = os.path.join(output_dir, "entry.png")
    try:
        os.makedirs(output_dir, exist_ok=True)
        shutil.copyfile(source_path, destination)
    except OSError:
        return None
    return destination


def main():
    source = entry_image_path()
    published = publish_entry(source)
    if published:
        print("Reindeer nap published to " + published)
    else:
        print("Reindeer nap ready at " + source)


if __name__ == "__main__":
    main()
