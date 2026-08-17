"""Generate spec pages from specs/.

Runs under the mkdocs-gen-files plugin. For every specs/NNNN-short-name/
folder with a specs.md, this script writes:

    specs/index.md            - an overview listing every archived change
    specs/<change>/index.md   - a page containing that change's specs.md

MkDocs auto-navigation (no explicit ``nav:`` in mkdocs.yml) picks these up
automatically, so archived changes appear on the site with zero manual nav
edits.
"""
from pathlib import Path

from mkdocs_gen_files import open as gen_open

SPECS_ROOT = Path("specs")


def main() -> None:
    if not SPECS_ROOT.is_dir():
        return

    changes = sorted(
        p for p in SPECS_ROOT.iterdir()
        if p.is_dir() and not p.name.startswith(("_", "."))
    )
    entries: list[tuple[str, str]] = []

    overview = ["# Archived specs", "", "One section per archived change."]
    for change in changes:
        spec_file = change / "specs.md"
        if not spec_file.exists():
            continue
        title = " ".join(
            part.title() for part in change.name.split("-")[1:]
        ) or change.name
        with gen_open(f"specs/{change.name}/index.md", "w") as f:
            f.write(f"# {title}\n\n")
            f.write(spec_file.read_text(encoding="utf-8"))
        entries.append((title, f"specs/{change.name}/index.md"))
        overview.append(f"- [{title}]({change.name}/index.md)")

    if not entries:
        return

    with gen_open("specs/index.md", "w") as f:
        f.write("\n".join(overview) + "\n")


main()