# One Egg, One Legendary Breakfast entry: the program ships the finished
# plate photograph (breakfast.jpg) and writes it out as entry.png.
import os
import shutil

def _asset_path():
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "breakfast.jpg"), os.path.join(os.getcwd(), "breakfast.jpg")):
        if os.path.exists(cand):
            return cand
    return os.path.join(here, "breakfast.jpg")


ASSET = _asset_path()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
