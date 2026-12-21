"""Build only the portable, hook-free public plugin; never package the repository."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "assets/icon.png",
    "mcp.json",
    "plugin.json",
    "skills/get-started/SKILL.md",
    "skills/memory-mesh/SKILL.md",
)


def build(output: Path, source: Path = ROOT / "plugins/codex") -> None:
    actual = {p.relative_to(source).as_posix() for p in source.rglob("*")
              if p.is_file() or p.is_symlink()}
    if actual != set(FILES):
        raise ValueError("Submission package file list changed; review before packaging")
    for name in FILES:
        path = source / name
        if not path.is_file() or any(p.is_symlink() for p in (path, *path.parents) if p != source.parent):
            raise ValueError("Submission package must contain regular files only")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for name in FILES:
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (source / name).read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
