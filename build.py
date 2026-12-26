import json
from pathlib import Path
from audit import rules, compile_sql

extra = {
    f"R{i:02}": dict(benefit=r["benefit"], sql=q)
    for i, (r, q) in enumerate(zip(rules, compile_sql()), 1)
}
html = (
    Path("template.html")
    .read_text(encoding="utf8")
    .replace("__SCRIPT__", Path("app.js").read_text(encoding="utf8"))
    .replace("__EXTRA__", json.dumps(extra))
    .replace("__ROWS__", Path("data/metrics.json").read_text())
)
Path("docs/index.html").write_text(html, encoding="utf8")
