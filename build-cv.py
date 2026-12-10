#!/usr/bin/env python3
"""Build cv.html from ~/Projects/resume/cv.tex so the web CV never drifts from the PDF.
Public copy: the phone line in the LaTeX header is not carried over (the header is written here).
Run after the CV changes:  python3 build-cv.py  (then commit and deploy as in README.md)."""
import re, html, pathlib, sys

SRC = pathlib.Path.home() / "Projects/resume/cv.tex"
OUT = pathlib.Path(__file__).resolve().parent / "cv.html"

def inline(t):
    t = t.replace("\\LaTeX", "LaTeX").replace("\\textasciitilde", "~").replace("\\~n", "ñ")
    t = re.sub(r"\\\\(\[[^\]]*\])?", "\x00BR\x00", t)
    t = t.replace("\\enspace", " ").replace("\\noindent", "").replace("\\para", "")
    t = t.replace("``", "\u201c").replace("''", "\u201d").replace("`", "\u2018")
    t = t.replace("---", "\u2014").replace("--", "\u2013")
    t = re.sub(r"\\([%$&_#])", r"\1", t)
    t = t.replace("\\ ", " ").replace("~", "\u00a0")
    t = t.replace("'", "\u2019")
    t = html.escape(t, quote=False)
    for _ in range(3):
        t = re.sub(r"\\textit\{([^{}]*)\}", r"<em>\1</em>", t)
        t = re.sub(r"\\textbf\{([^{}]*)\}", r"<strong>\1</strong>", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    t = t.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", t).strip().replace("\x00BR\x00", "<br>")

def args(s, i, n):
    """Read n brace groups starting at s[i]; return (list, end)."""
    out = []
    for _ in range(n):
        while s[i] in " \n": i += 1
        assert s[i] == "{", s[i:i+40]
        depth, j = 0, i
        while True:
            if s[j] == "{" and s[j-1] != "\\": depth += 1
            elif s[j] == "}" and s[j-1] != "\\":
                depth -= 1
                if depth == 0: break
            j += 1
        out.append(s[i+1:j]); i = j + 1
    return out, i

def body(tex):
    b = tex.split("\\begin{document}", 1)[1].split("\\end{document}", 1)[0]
    b = re.sub(r"\\begin\{center\}.*?\\end\{center\}", "", b, flags=re.S)
    return b

def convert(b):
    out, i, in_list, para = [], 0, False, []
    def flush():
        if para:
            text = inline(" ".join(para)).strip()
            if text: out.append(f"<p>{text}</p>")
            para.clear()
    lines = b.split("\n")
    buf = "\n".join(lines)
    tokens = re.split(r"(\\section\{[^}]*\}|\\subsection\{[^}]*\}|\\begin\{itemize\}|\\end\{itemize\}|\\item\b|\\pub\{|\\entry\{|\\para)", buf)
    k = 0
    item_open = False
    while k < len(tokens):
        tok = tokens[k]
        if tok.startswith("\\section{"):
            flush(); out.append(f"<h2>{inline(tok[9:-1])}</h2>")
        elif tok.startswith("\\subsection{"):
            flush(); out.append(f"<h3>{inline(tok[12:-1])}</h3>")
        elif tok == "\\begin{itemize}":
            flush(); out.append("<ul>")
        elif tok == "\\end{itemize}":
            if item_open: out.append("</li>"); item_open = False
            out.append("</ul>")
        elif tok == "\\item":
            if item_open: out.append("</li>")
            out.append("<li>"); item_open = True
        elif tok == "\\pub{":
            rest = "{" + tokens[k+1]
            (a, bb, c), end = args(rest, 0, 3)
            if item_open: out.append("</li>")
            out.append(f"<li>{inline(a)} \u2014 <em>{inline(bb)}</em>, {inline(c)}.")
            item_open = True
            tokens[k+1] = rest[end:].lstrip(".")
        elif tok == "\\entry{":
            flush()
            rest = "{" + tokens[k+1]
            (a, bb, c, d), end = args(rest, 0, 4)
            out.append(f'<div class="entry"><p class="entry-head"><strong>{inline(a)}</strong> <span class="where">{inline(bb)}</span></p>'
                       f'<p class="entry-sub"><em>{inline(c)}</em> <span class="when">{inline(d)}</span></p></div>')
            tokens[k+1] = rest[end:]
        elif tok == "\\para":
            flush()
        else:
            text = tok.strip()
            if text:
                if item_open: out.append(inline(text))
                else: para.append(text)
        k += 1
    flush()
    return "\n".join(out)

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Liam Freaney — CV</title>
<meta name="description" content="CV of Liam Freaney, Providence, Rhode Island: public data projects, public records, published writing, analytics career and education.">
<meta name="author" content="Liam Freaney">
<link rel="canonical" href="https://liamfreaney.com/cv">
<meta property="og:type" content="profile">
<meta property="og:title" content="Liam Freaney — CV">
<meta property="og:url" content="https://liamfreaney.com/cv">
<meta property="og:image" content="https://liamfreaney.com/liam-freaney.jpg">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main class="cv">
<header>
<p class="place"><a href="/">Liam Freaney</a></p>
<h1>Liam Freaney</h1>
<p class="place">Curriculum vitae &middot; Providence, Rhode Island &middot; <a href="mailto:lfreaney@gmail.com">lfreaney@gmail.com</a></p>
<p class="place"><a href="/work">Work</a> &middot; <a href="/writing">Writing</a></p>
</header>
"""
FOOT = """
<p class="place updated">Generated from the CV source on {date}.</p>
</main>
</body>
</html>
"""

def main():
    tex = SRC.read_text(encoding="utf-8")
    content = convert(body(tex))
    assert "419.7395" not in content and "419-7395" not in content, "phone number would be published"
    import datetime
    OUT.write_text(HEAD + content + FOOT.format(date=datetime.date.today().strftime("%b. %-d, %Y")), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
