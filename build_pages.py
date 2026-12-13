"""Build a standalone GitHub Pages site without exporting learner data."""

import json
import shutil
import tempfile
from pathlib import Path

from academy.http_server import create_service

ROOT = Path(__file__).resolve().parent


def build(output: Path = ROOT / "_site") -> None:
    output.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "static", output, dirs_exist_ok=True)
    with tempfile.TemporaryDirectory() as temporary:
        curriculum = create_service(Path(temporary)).get_curriculum()
    (output / "curriculum.json").write_text(
        json.dumps(curriculum, ensure_ascii=False), encoding="utf-8"
    )
    html = (output / "index.html").read_text(encoding="utf-8")
    html = html.replace('src="js/api.js"', 'src="js/pages-api.js"')
    (output / "index.html").write_text(html, encoding="utf-8")
    (output / ".nojekyll").touch()
    print(f"Built {len(curriculum['classes'])} classes in {output}")


if __name__ == "__main__":
    build()
