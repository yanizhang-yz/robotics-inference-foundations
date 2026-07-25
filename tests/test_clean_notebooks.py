import json

from scripts.clean_notebooks import clean_notebook


def test_clean_notebook_removes_outputs_counts_and_local_metadata(tmp_path):
    path = tmp_path / "lesson.ipynb"
    path.write_text(json.dumps({
        "cells": [{
            "cell_type": "code",
            "execution_count": 7,
            "metadata": {},
            "outputs": [{"output_type": "stream", "text": ["sensitive output\n"]}],
            "source": ["print('hello')\n"],
        }],
        "metadata": {
            "kernelspec": {
                "display_name": "robotics-inference-foundations",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3.11.9"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }))

    assert clean_notebook(path) is True
    cleaned = json.loads(path.read_text())
    assert cleaned["cells"][0]["execution_count"] is None
    assert cleaned["cells"][0]["outputs"] == []
    assert cleaned["cells"][0]["source"] == ["print('hello')\n"]
    assert cleaned["metadata"]["kernelspec"]["display_name"] == "Python 3"
    assert "version" not in cleaned["metadata"]["language_info"]


def test_clean_notebook_is_idempotent(tmp_path):
    path = tmp_path / "clean.ipynb"
    path.write_text(json.dumps({
        "cells": [],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }, indent=1) + "\n")

    clean_notebook(path)
    first = path.read_bytes()
    assert clean_notebook(path) is False
    assert path.read_bytes() == first
