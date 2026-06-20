import argparse, json
from .engine import render

def main():
    p = argparse.ArgumentParser(prog="mini-jinja")
    p.add_argument("template")
    p.add_argument("--context", default="{}")
    args = p.parse_args()
    ctx = json.loads(args.context)
    tpl = open(args.template).read() if args.template.endswith(".txt") else args.template
    print(render(tpl, ctx))

if __name__ == "__main__":
    main()
