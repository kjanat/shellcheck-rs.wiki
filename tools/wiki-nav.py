#!/usr/bin/env python3
import re
import sys
import unicodedata
from pathlib import Path

REPO = "https://github.com/kjanat/shellcheck-rs"
UPSTREAM = "https://github.com/koalaman/shellcheck"
TOP = "**[⬆ Top](#idtop)**"
PAGE = re.compile(r"^(\d{2}) (.+)\.md$")
NUMBERED = re.compile(r"^\d+(?:\.\d+)*\s+")


def slug(text):
    text = re.sub(r"\]\[[^\]]*\]|\]\([^)]*\)", "]", text)
    kept = (
        c
        for c in text.lower()
        if c.isalnum() or c in " -_" or unicodedata.category(c).startswith("M")
    )
    return "".join(kept).replace(" ", "-")


def label(text):
    text = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", text)
    return re.sub(r"\[([^\]]*)\]", r"\1", text).strip()


def renumber(path, n, title):
    lines = path.read_text().split("\n")
    sections = []
    fence = False
    k = 0
    for i, line in enumerate(lines):
        if line.startswith("```"):
            fence = not fence
        if fence:
            continue
        if line.startswith("# "):
            lines[i] = f"# {n} {title}"
        elif line.startswith("## "):
            k += 1
            text = NUMBERED.sub("", line[3:].strip())
            heading = f"{n}.{k} {text}"
            lines[i] = f"## {heading}"
            sections.append((heading, label(text)))
    path.write_text("\n".join(lines))
    return sections


def badge(loc):
    return f'<img height="15px" src="https://img.shields.io/badge/loc-{loc.replace("-", "--")}-808080" alt="Location {loc}">'


def nav(prev, nxt, labels):
    cells = []
    if prev:
        cells.append(
            f'<td align="center"><a href="{prev}" title="Previous page">{"⬅️ Previous" if labels else "⬅️"}</a></td>'
        )
    cells.append(
        f'<td align="center"><a href="Home" title="Home">{"🏠 Home" if labels else "🏠"}</a></td>'
    )
    if nxt:
        cells.append(
            f'<td align="center"><a href="{nxt}" title="Next page">{"Next ➡️" if labels else "➡️"}</a></td>'
        )
    return '<table align="center"><tr>\n' + "\n".join(cells) + "\n</tr></table>"


def toc(index, current):
    parts = ['<a href="Home">Home</a>', ""]
    for n, url, title, sections in index:
        parts.append(f"<details{' open' if n == current else ''}>")
        parts.append(f'<summary><a href="{url}">{n}&ensp;{title}</a></summary>')
        parts.append("")
        for heading, text in sections:
            parts.append(
                f"&emsp;[{heading.split(' ', 1)[0]}&ensp;{text}]({url}#{slug(heading)})<br>"
            )
        parts.append("</details>")
        parts.append("")
    return "\n".join(parts).rstrip("\n")


def sidebar(index, current, loc, prev, nxt):
    return (
        "\n\n".join([
            f"### Wiki contents&ensp;{badge(loc)}",
            nav(prev, nxt, False),
            toc(index, current),
            '<table align="center"><tr><td><a href="#idend"><strong>⬇️ End of page</strong></a></td></tr></table>',
        ])
        + "\n"
    )


def footer(loc, prev, nxt):
    return (
        "\n\n".join([
            f'<p align="right">{badge(loc)}</p>',
            nav(prev, nxt, True),
            '<p align="center"><strong>shellcheck-rs knowledge base&nbsp;&middot;&nbsp;Copyright &copy; 2026 Kaj Kowalski</strong></p>',
            '<p align="center">\n'
            '<a href="#idtop">⬆️ Top</a>&emsp;|&emsp;\n'
            f'<a href="{REPO}">Main repository</a>&emsp;|&emsp;\n'
            f'<a href="{REPO}/pulls">Pull requests</a>&emsp;|&emsp;\n'
            f'<a href="{UPSTREAM}">Upstream ShellCheck</a></p>',
        ])
        + "\n"
    )


def main():
    wiki = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent.parent
    )
    index = []
    for folder in sorted(wiki.glob("[0-9][0-9]-0000")):
        pages = [(p, m) for p in folder.glob("*.md") if (m := PAGE.match(p.name))]
        if len(pages) != 1:
            sys.exit(
                f"{folder.name}: expected one page named 'NN Title.md', found {[p.name for p, _ in pages]}"
            )
        page, match = pages[0]
        number, title = match.groups()
        if folder.name != f"{number}-0000":
            sys.exit(
                f"{page}: page number {number} does not match folder {folder.name}"
            )
        n = int(number)
        index.append((n, page.stem.replace(" ", "-"), title, renumber(page, n, title)))
    if not index:
        sys.exit(f"{wiki}: no NN-0000 page folders")

    urls = [url for _, url, _, _ in index]
    (wiki / "_Sidebar.md").write_text(sidebar(index, None, "root", None, urls[0]))
    (wiki / "_Footer.md").write_text(footer("root", None, urls[0]))
    for i, (n, _, _, _) in enumerate(index):
        prev = urls[i - 1] if i > 0 else None
        nxt = urls[i + 1] if i + 1 < len(urls) else None
        loc = f"{n:02d}-0000"
        (wiki / loc / "_Sidebar.md").write_text(sidebar(index, n, loc, prev, nxt))
        (wiki / loc / "_Footer.md").write_text(footer(loc, prev, nxt))


main()
