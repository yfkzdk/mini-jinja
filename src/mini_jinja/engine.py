"""Template engine — Jinja2-compatible subset. Regex tokenizer + recursive render."""

import re

TOKEN_RE = re.compile(r"(\{\{.*?\}\}|{%.*?%})")


def tokenize(template: str) -> list[tuple[str, str]]:
    """Split template into (TYPE, content) tokens."""
    if not template:
        return []
    parts = TOKEN_RE.split(template)
    tokens = []
    for part in parts:
        if not part:
            continue
        if part.startswith("{{") and part.endswith("}}"):
            inner = part[2:-2].strip()
            if "|" in inner:
                var, filt = inner.split("|", 1)
                tokens.append(("VAR_FILTER", (var.strip(), filt.strip())))
            else:
                tokens.append(("VAR", inner))
        elif part.startswith("{%") and part.endswith("%}"):
            inner = part[2:-2].strip()
            if inner.startswith("if "):
                tokens.append(("BLOCK_IF", inner[3:].strip()))
            elif inner == "endif":
                tokens.append(("BLOCK_ENDIF", ""))
            elif inner.startswith("for "):
                parts_for = inner[4:].strip().split(" in ")
                tokens.append(("BLOCK_FOR", (parts_for[0].strip(), parts_for[1].strip())))
            elif inner == "endfor":
                tokens.append(("BLOCK_ENDFOR", ""))
        else:
            tokens.append(("TEXT", part))
    return tokens


FILTERS = {
    "upper": str.upper,
    "lower": str.lower,
}


def _render_tokens(tokens: list, ctx: dict, start: int = 0) -> tuple[str, int]:
    """Recursively render tokens from start index. Returns (output, next_index)."""
    output = []
    i = start
    while i < len(tokens):
        ttype, tval = tokens[i]

        if ttype == "TEXT":
            output.append(tval)
            i += 1
        elif ttype == "VAR":
            if tval not in ctx:
                raise KeyError(f"Variable '{tval}' not found in context")
            output.append(str(ctx[tval]))
            i += 1
        elif ttype == "VAR_FILTER":
            var, filt = tval
            if var not in ctx:
                raise KeyError(f"Variable '{var}' not found")
            val = ctx[var]
            if filt in FILTERS:
                val = FILTERS[filt](str(val))
            output.append(str(val))
            i += 1
        elif ttype == "BLOCK_IF":
            condition = ctx.get(tval, False)
            inner_result, next_i = _render_tokens(tokens, ctx, i + 1)
            if condition:
                output.append(inner_result)
            i = next_i
        elif ttype == "BLOCK_ENDIF":
            return "".join(output), i + 1
        elif ttype == "BLOCK_FOR":
            var_name, list_name = tval
            items = ctx.get(list_name, [])
            inner_start = i + 1
            for item in items:
                sub_ctx = {**ctx, var_name: item}
                inner_result, _ = _render_tokens(tokens, sub_ctx, inner_start)
                output.append(inner_result)
            depth = 1
            i += 1
            while i < len(tokens) and depth > 0:
                if tokens[i][0] == "BLOCK_FOR":
                    depth += 1
                elif tokens[i][0] == "BLOCK_ENDFOR":
                    depth -= 1
                i += 1
        elif ttype == "BLOCK_ENDFOR":
            return "".join(output), i + 1
        else:
            i += 1
    return "".join(output), i


def render(template: str, context: dict) -> str:
    tokens = tokenize(template)
    result, _ = _render_tokens(tokens, context)
    return result
