import yaml, pathlib, json, os, subprocess
from jinja2 import Environment, FileSystemLoader

root = pathlib.Path(__file__).resolve().parents[1]
data = root / "_data" / "catalog.yml"
tpl_dir = root / "scripts" / "templates"
out_html = root / "downloads" / "tds"
out_html.mkdir(parents=True, exist_ok=True)

env = Environment(loader=FileSystemLoader(str(tpl_dir)), autoescape=False)
tpl = env.get_template("tds.html.j2")

payload = yaml.safe_load(data.read_text(encoding="utf-8")) or {}
for p in payload.get("products", []):
    handle = p["handle"]
    # Build EN HTML
    html = tpl.render(item=p, lang="en")
    (out_html / f"{handle}.html").write_text(html, encoding="utf-8")
    # Try to produce PDF if wkhtmltopdf available
    pdf_path = out_html / f"{handle}.pdf"
    try:
        subprocess.run(["wkhtmltopdf", str(out_html / f"{handle}.html"), str(pdf_path)], check=True)
    except Exception as e:
        # Fallback: leave HTML only; PDF may be created in CI
        pass

print("Spec HTML generated. PDF will be created in CI if wkhtmltopdf is installed.")
