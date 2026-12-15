"""Build the two linked GitHub Pages documents without changing offline artifacts."""
from pathlib import Path
from shutil import copyfile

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
    video_link = '<a href="https://youtube.com/shorts/B3B9RpvBM-4" rel="noopener noreferrer">Watch the 48-second demonstration on YouTube (external)</a>'
    dashboard = dashboard.replace('</header>', '<p style="color:#bcecf6"><span style="color:inherit">' + video_link.replace('<a ', '<a style="color:inherit" ') + '</span></p></header>', 1)
    editor = editor.replace('<main>', '<main><p>' + video_link + '</p>', 1)
    teacher_pdf = "TERRAIN_Grade8_STEM_Teacher_Package.pdf"
    copyfile(Path(__file__).resolve().parents[1] / "docs" / teacher_pdf, directory / teacher_pdf)
    teacher_link = '<a href="' + teacher_pdf + '">Free Grade 8 STEM teacher package (PDF)</a>'
    dashboard = dashboard.replace('</header>', '<p style="color:#bcecf6">' + teacher_link.replace('<a ', '<a style="color:inherit" ') + '</p></header>', 1)
    editor = editor.replace('<main>', '<main><p>' + teacher_link + '</p>', 1)
    (directory / "index.html").write_text(dashboard, encoding="utf-8")
    (directory / "editor.html").write_text(editor, encoding="utf-8")


if __name__ == "__main__":
    build_site(Path("_site"))
