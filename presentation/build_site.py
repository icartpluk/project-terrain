"""Build the two linked GitHub Pages documents without changing offline artifacts."""
from pathlib import Path

import build
from animate import map_collection, render_html


def build_site(directory):
    directory.mkdir(parents=True, exist_ok=True)
    dashboard = build.render_html(build.simulation_payload())
    dashboard = dashboard.replace(
        '</header>',
        '<a class="badge" style="color:inherit" href="editor.html">Map editor ↗</a></header>',
        1,
    )
    editor = render_html(map_collection()).replace(
        '<main>', '<main><a href="index.html">← Operations dashboard</a>', 1
    ).replace('<details id="editing">', '<details id="editing" open>', 1)
    (directory / "index.html").write_text(dashboard, encoding="utf-8")
    (directory / "editor.html").write_text(editor, encoding="utf-8")


if __name__ == "__main__":
    build_site(Path("_site"))
