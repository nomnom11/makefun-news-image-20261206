"""news-image-20261206 entrypoint (copy-only).

Copies the pre-rendered entry.png shipped next to this file into
MAKEFUN_OUTPUT_DIR as entry.png. Standard library only; no network,
no image libraries, fully deterministic.
"""
import os
import shutil


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    # Write via a temp file + atomic rename so a partial write is never
    # mistaken for the finished entry.
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


if __name__ == "__main__":
    main()
