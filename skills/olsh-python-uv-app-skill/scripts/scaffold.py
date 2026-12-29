"""Render a uv app into a new directory."""

import argparse
import re
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets/template"


def main() -> None:
    """Create a standalone starter.

    How:
        1. Validate the destination basename as a project slug.
        2. Reserve a new directory so existing work cannot be overwritten.
        3. Expand template paths and content with the project name.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    dest = parser.parse_args().destination.expanduser()
    name = dest.name
    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", name):
        parser.error("Use a lowercase project slug such as weather-cli.")
    try:
        dest.mkdir(parents=True)
    except FileExistsError:
        parser.error(f"Destination already exists: {dest}")
    for source in TEMPLATE.rglob("*.tmpl"):
        target = dest / source.relative_to(TEMPLATE).with_suffix("")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(source.read_text().replace("@project@", name))
    print(dest.resolve())


if __name__ == "__main__":
    main()
