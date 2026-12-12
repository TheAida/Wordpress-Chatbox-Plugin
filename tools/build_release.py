"""Build the WordPress.org install ZIP without repository-only resources."""

from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile


def build():
    root = Path(__file__).resolve().parents[1]
    main = (root / "aivandis-sales-chatbox-for-aida.php").read_text(encoding="utf-8")
    version = re.search(r"^ \* Version:\s+(\d+\.\d+\.\d+)\s*$", main, re.M).group(1)
    readme = (root / "readme.txt").read_text(encoding="utf-8")
    if not re.search(rf"^Stable tag: {re.escape(version)}\s*$", readme, re.M):
        raise ValueError("Plugin version and readme stable tag must match")
    files = [root / name for name in ("aivandis-sales-chatbox-for-aida.php", "uninstall.php", "index.php", "readme.txt", "LICENSE")]
    for directory in ("admin", "assets", "includes"):
        files.extend(p for p in (root / directory).rglob("*") if p.is_file())
    allowed_extensions = {".php", ".js", ".css", ".png"}
    for path in files[5:]:
        if path.is_symlink() or path.suffix not in allowed_extensions or any(part.startswith(".") for part in path.relative_to(root).parts):
            raise ValueError(f"Unexpected runtime file: {path.relative_to(root)}")
    output = root / "dist" / f"aivandis-sales-chatbox-for-aida-{version}.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for path in sorted(files):
            archive.write(path, "aivandis-sales-chatbox-for-aida/" + path.relative_to(root).as_posix())
    with ZipFile(output) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP integrity check failed")
        print(f"Built {output} ({len(archive.namelist())} files)")
    return output


if __name__ == "__main__":
    build()
