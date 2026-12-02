"""Prepare a deposited text's lists for Python-Markdown, without changing a word of it.

Python-Markdown starts a list only after a blank line, and nests a list only at four spaces. The deposited texts write a list
straight after its lead-in line and nest at two or three spaces, so the lists render as running text. This inserts the blank
line before a list that follows a line of prose, and widens a nested item's indent to four spaces per level. Fenced code
(the SPXI capsule) is left as it stands.
    from md_lists import prepare; t = prepare(t)
"""
import re

ITEM = re.compile(r"^( *)([-*+]|\d+\.) ")


def prepare(t):
    out, fence, prev = [], False, ""
    stack = []                                     # indents of the open list levels, as written
    for line in t.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence; out.append(line); prev = line; stack = []; continue
        if fence:
            out.append(line); prev = line; continue
        m = ITEM.match(line)
        if m:
            ind = len(m.group(1))
            while stack and ind < stack[-1]: stack.pop()
            if not stack or ind > stack[-1]: stack.append(ind)
            level = len(stack) - 1
            if prev.strip() and not ITEM.match(prev):   # after prose, or after a paragraph inside an item
                out.append("")
            out.append("    " * level + line.lstrip()); prev = line; continue
        if not line.strip():
            out.append(line); prev = line; continue
        if stack and line.startswith(" "):        # a continuation or a paragraph inside an item: as deep as the items it sits inside
            c = len(line) - len(line.lstrip())
            out.append("    " * max(1, sum(1 for x in stack if x < c)) + line.lstrip()); prev = line; continue
        stack = []; out.append(line); prev = line
    return "\n".join(out)
