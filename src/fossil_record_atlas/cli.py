"""CLI: demo | explore <file.json> | grafico [path] | serve | --version"""
import json, sys
from . import __version__
from .core import compute, demo
from .grafico import grafico_svg
def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] == "demo": print(json.dumps(demo(), indent=2, ensure_ascii=False)); return 0
    if a[0] in ("--version", "version"): print(f"ara1638 {__version__}"); return 0
    if a[0] == "explore":
        if len(a) < 2: print("usage: explore <file.json>", file=sys.stderr); return 2
        with open(a[1], encoding="utf-8") as f: data = json.load(f)
        try: print(json.dumps({"input": data, "result": compute(data)}, indent=2, ensure_ascii=False))
        except ValueError as e: print(json.dumps({"error": str(e)})); return 1
        return 0
    if a[0] == "grafico":
        svg = grafico_svg()
        if len(a) > 1:
            with open(a[1], "w", encoding="utf-8") as f: f.write(svg)
        else: sys.stdout.write(svg)
        return 0
    if a[0] == "serve":
        from .server import serve; serve(); return 0
    print(__doc__, file=sys.stderr); return 2
