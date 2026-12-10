#!/usr/bin/env python3
"""Generate Wails desktop, tray, and Windows ICO assets from speedboat-icon.jpeg."""

from pathlib import Path
from PIL import Image


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    src_path = repo_root / "speedboat-icon.jpeg"
    if not src_path.is_file():
        raise FileNotFoundError(f"Source icon not found: {src_path}")

    appicon_path = repo_root / "gui" / "build" / "appicon.png"
    trayicon_path = repo_root / "gui" / "build" / "trayicon.png"
    win_ico_path = repo_root / "gui" / "build" / "windows" / "icon.ico"

    appicon_path.parent.mkdir(parents=True, exist_ok=True)
    win_ico_path.parent.mkdir(parents=True, exist_ok=True)

    resample_lanczos = (
        Image.Resampling.LANCZOS if hasattr(Image, "Resampling") else Image.LANCZOS
    )

    with Image.open(src_path) as img:
        rgba = img.convert("RGBA")

        appicon = rgba.resize((1024, 1024), resample_lanczos)
        appicon.save(appicon_path, format="PNG")

        trayicon = rgba.resize((64, 64), resample_lanczos)
        trayicon.save(trayicon_path, format="PNG")

        ico_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        rgba.save(win_ico_path, format="ICO", sizes=ico_sizes)

    print(f"Generated {appicon_path}")
    print(f"Generated {trayicon_path}")
    print(f"Generated {win_ico_path}")


if __name__ == "__main__":
    main()
