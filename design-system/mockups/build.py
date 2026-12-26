"""Genera mockups/index.html autocontenido a partir de src.html."""
import base64, pathlib
here = pathlib.Path(__file__).parent
root = here.parent
html = (here / "src.html").read_text(encoding="utf-8")
for name in ("tokens.css", "ui.css"):
    html = html.replace(f'<link rel="stylesheet" href="../{name}">', "<style>" + (root / name).read_text(encoding="utf-8") + "</style>")
logo = base64.b64encode((root / "assets/logo.svg").read_bytes()).decode()
html = html.replace("../assets/logo.svg", "data:image/svg+xml;base64," + logo)
(here / "index.html").write_text(html, encoding="utf-8", newline="\n")
