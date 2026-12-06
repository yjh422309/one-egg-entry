import os
import shutil

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "breakfast.jpg")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
