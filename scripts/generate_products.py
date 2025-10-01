
import yaml, pathlib

root = pathlib.Path(__file__).resolve().parents[1]
data = root / "_data" / "catalog.yml"
outdir_en = root / "_products"
outdir_ar = root / "ar" / "_products"
outdir_en.mkdir(exist_ok=True, parents=True)
outdir_ar.mkdir(exist_ok=True, parents=True)

def render_body(notes, compliance_dict):
    lines = []
    if notes:
        lines.append(notes)
    if compliance_dict:
        lines.append("\n**Compliance / Notes by Region**")
        for region, items in compliance_dict.items():
            lines.append(f"\n- **{region}**:")
            for it in items:
                lines.append(f"  - {it}")
    return "\n".join(lines).strip()

def write_product(path, meta, body, lang="en"):
    fm = ["---"]
    for key in ["title","category","purity","moisture","packaging","source","iodized","anti_caking","size"]:
        if key in meta and meta[key] is not None:
            fm.append(f"{key}: {meta[key]}")
    if "regions" in meta and meta["regions"]:
        fm.append("regions:")
        for r in meta["regions"]:
            fm.append(f"  - {r}")
    if lang == "ar":
        fm.append("lang: ar")
    if "downloads" in meta:
        fm.append("downloads:")
        for d in meta["downloads"]:
            fm.append(f"  - label: {d['label']}")
            fm.append(f"    url: {d['url']}")
    fm.append("---")
    path.write_text("\n".join(fm) + "\n" + (body or "") + "\n", encoding="utf-8")

with open(data, "r", encoding="utf-8") as f:
    payload = yaml.safe_load(f) or {}

count_en = count_ar = 0
for p in payload.get("products", []):
    m = dict(p)
    if "sizes" in m:
        m["size"] = ", ".join(m["sizes"])
    handle = m["handle"]
    # English
    notes_en = render_body(p.get("notes",""), p.get("compliance", {}))
    write_product(outdir_en / f"{handle}.md", m, notes_en, "en")
    count_en += 1
    # Arabic
    m_ar = dict(m)
    if "ar_title" in p:
        m_ar["title"] = p["ar_title"]
    notes_ar = render_body(p.get("ar_notes", p.get("notes","")), p.get("ar_compliance", {}))
    write_product(outdir_ar / f"{handle}.md", m_ar, notes_ar, "ar")
    count_ar += 1

print(f"Generated EN {count_en} and AR {count_ar} products with compliance sections")
