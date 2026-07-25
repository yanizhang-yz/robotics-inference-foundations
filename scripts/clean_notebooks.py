from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence


def clean_notebook(path: Path) -> bool:
    notebook = json.loads(path.read_text())
    original = json.dumps(notebook, sort_keys=True)

    for cell in notebook.get("cells", []):
        if cell.get("cell_type") == "code":
            cell["execution_count"] = None
            cell["outputs"] = []

    metadata = notebook.setdefault("metadata", {})
    kernelspec = metadata.setdefault("kernelspec", {})
    kernelspec.update({
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    })
    language_info = metadata.setdefault("language_info", {"name": "python"})
    language_info["name"] = "python"
    language_info.pop("version", None)

    changed = json.dumps(notebook, sort_keys=True) != original
    if changed:
        path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n")
    return changed


def main(arguments: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", type=Path)
    options = parser.parse_args(arguments)
    for path in options.paths:
        clean_notebook(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
