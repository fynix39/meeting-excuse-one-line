"""Meeting Excuse: write a one-line excuse for missing a meeting.

The joke turns the usual lateness excuse upside down. The narrator did
not oversleep, get stuck in traffic, or forget the meeting at all. They
arrived too early, panicked at the thought of being the first person in
the room, hid in the bathroom to wait for other people, and only came
out once everyone else had already left. Being early caused the absence.

Running this module writes that single line, followed by a newline, to
``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable. When the variable is not
set, the default output directory is ``/output``.

Only the Python standard library is used.
"""

import os
import stat

LINE = (
    "Sorry, I arrived early, panicked at being first, "
    "hid in the bathroom, and emerged after everyone left."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

# 0644 (owner read/write, everyone else read-only). Naming the mode
# makes the chmod below self-explanatory: the entry file must stay
# readable by whoever collects it, even when the process umask or a
# previous run would otherwise leave it with restrictive permissions.
OUTPUT_MODE = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH


def output_path() -> str:
    """Return the path of the entry file to write.

    The directory comes from ``MAKEFUN_OUTPUT_DIR`` when that variable
    is set to a non-empty value; otherwise the default ``/output``
    directory is used. The file name is always ``entry.txt``.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return os.path.join(directory, OUTPUT_FILENAME)


def main() -> None:
    """Write the excuse line to the entry file.

    The parent directory is created if it does not exist yet. The line
    is encoded as UTF-8 and terminated with a single newline, so the
    file contains exactly one line of text. The file mode is set to
    0644 so the result is readable regardless of the umask or of any
    restrictive mode left behind by an earlier run.
    """
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    # Apply the mode explicitly instead of trusting the umask, so a
    # pre-existing entry.txt with tighter permissions cannot hide the
    # result from the reader that collects it afterwards.
    os.chmod(path, OUTPUT_MODE)


if __name__ == "__main__":
    main()
