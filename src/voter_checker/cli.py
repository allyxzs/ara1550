"""CLI: demo | check <file.json> | grafico [out.svg] | serve | --version"""
import argparse, json, sys
from .core import analyze, chart_svg, demo_payload
from .server import serve
def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1550 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1550")
    ap.add_argument("cmd", nargs="?", default="demo", choices=["demo", "check", "grafico", "serve"])
    ap.add_argument("arg", nargs="?"); ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        print(json.dumps(analyze(demo_payload()), ensure_ascii=False, indent=2)); return 0
    if a.cmd == "check":
        if not a.arg: print("usage: ara1550 check exemplo/voter.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f: payload = json.load(f)
        print(json.dumps(analyze(payload), ensure_ascii=False, indent=2)); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f: f.write(chart_svg())
        print("wrote", out); return 0
    serve(); return 0
