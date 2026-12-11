#!/usr/bin/env python3
"""Word-level diff of two revisions of the Introduction, as a LaTeX fragment.

The fragment is the body of ``review/Introduction_R3_vs_Final.pdf``:

  1. per-paragraph word-level diff (deletions struck through in red, additions
     in bold blue), in the paragraph order of the later revision;
  2. the earlier text in full, unedited;
  3. the later text in full, unedited.

Paragraphs are first aligned monotonically by token similarity; paragraphs left
unpaired by that alignment are then paired with each other when they are
similar enough (a paragraph that was moved and reworded), and are marked as
moved.  A paragraph of the later revision with no partner is shown as an
addition.  Tokens are whitespace-separated, so inline mathematics such as
``$v_{T,\infty}=\sqrt{\mu/\rho}\,l_{\mathrm{eff}}/(\sqrt{10}\,\ell_{\mathrm{i}})$``
stays intact.  Tokens are escaped for LaTeX outside mathematics.

Citation keys are printed in brackets (``[key]``) because the document carries
no reference list.

Usage:  python3 diff_intro.py OLD.tex NEW.tex OUT.tex
"""
import difflib
import re
import sys

ESCAPES = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_"}
MOVE_THRESHOLD = 0.50


def escape(token):
    """Escape a token for LaTeX, leaving mathematics and command sequences."""
    out, i = [], 0
    while i < len(token):
        c = token[i]
        if c == "\\" and i + 1 < len(token) and token[i + 1].isalpha():
            j = i + 1
            while j < len(token) and token[j].isalpha():
                j += 1
            out.append(token[i:j])
            i = j
            if i < len(token) and token[i] == "{":
                # argument of a command (\cite{...}, \ref{...}): keep it
                # verbatim, underscores included, and copy the balanced group
                depth = 0
                while i < len(token):
                    out.append(token[i])
                    if token[i] == "{":
                        depth += 1
                    elif token[i] == "}":
                        depth -= 1
                        if depth == 0:
                            i += 1
                            break
                    i += 1
            continue
        if c == "$":
            j = token.find("$", i + 1)
            if j < 0:
                out.append(r"\$")
                i += 1
                continue
            out.append(token[i:j + 1])
            i = j + 1
            continue
        if c in ESCAPES:
            out.append(ESCAPES[c])
        elif c in "{}":
            out.append(c)
        elif c == "^":
            out.append(r"\textasciicircum{}")
        else:
            out.append(c)
        i += 1
    return "".join(out)


def paragraphs(path):
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"(?<!\\)%.*", "", text)
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def similarity(a, b):
    return difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False).ratio()


def align(old, new):
    """Monotonic alignment of paragraph lists by token similarity.

    Returns a list of (old_index or None, new_index or None).
    """
    m, n = len(old), len(new)
    GAP = 0.30
    ratio = [[similarity(old[i], new[j]) for j in range(n)] for i in range(m)]
    score = [[0.0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        score[i][0] = -GAP * i
    for j in range(1, n + 1):
        score[0][j] = -GAP * j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            score[i][j] = max(score[i - 1][j - 1] + ratio[i - 1][j - 1],
                              score[i - 1][j] - GAP,
                              score[i][j - 1] - GAP)
    pairs, i, j = [], m, n
    while i > 0 or j > 0:
        if i > 0 and j > 0 and abs(score[i][j] - (score[i - 1][j - 1] + ratio[i - 1][j - 1])) < 1e-12:
            pairs.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif i > 0 and abs(score[i][j] - (score[i - 1][j] - GAP)) < 1e-12:
            pairs.append((i - 1, None))
            i -= 1
        else:
            pairs.append((None, j - 1))
            j -= 1
    pairs = pairs[::-1]

    # second pass: pair leftovers that are clearly the same paragraph, moved
    free_old = [a for a, b in pairs if b is None]
    free_new = [b for a, b in pairs if a is None]
    cand = sorted(((similarity(old[a], new[b]), a, b) for a in free_old for b in free_new),
                  reverse=True)
    taken_old, taken_new, extra = set(), set(), []
    for r, a, b in cand:
        if r >= MOVE_THRESHOLD and a not in taken_old and b not in taken_new:
            taken_old.add(a)
            taken_new.add(b)
            extra.append((a, b))
    if extra:
        keep = [(a, b) for a, b in pairs if not (a in taken_old or b in taken_new)]
        pairs = sorted(keep + extra, key=lambda p: (p[1] if p[1] is not None else -1))
    return pairs


def moved(pairs):
    """Indices (by pair position) whose relative order differs between revisions."""
    both = [(a, b) for a, b in pairs if a is not None and b is not None]
    out = set()
    for a, b in both:
        if any((a - a2) * (b - b2) < 0 for a2, b2 in both):
            out.add((a, b))
    return out


def diff_tokens(a, b, stats):
    """Return LaTeX for the word-level diff of two token lists."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            stats["equal"] += i2 - i1
            out.append(" ".join(escape(t) for t in a[i1:i2]))
        else:
            stats["removed"] += i2 - i1
            stats["added"] += j2 - j1
            if i2 > i1:
                out.append(r"\textcolor{red}{\sout{" + " ".join(escape(t) for t in a[i1:i2]) + "}}")
            if j2 > j1:
                out.append(r"\textcolor{blue}{\textbf{" + " ".join(escape(t) for t in b[j1:j2]) + "}}")
    return " ".join(out)


def plain(paragraph):
    return " ".join(escape(t) for t in paragraph.split())


def breakable_keys(text):
    """Make ``\\cite{...}`` key lists breakable when printed in typewriter face.

    A break point is inserted after every comma (with a little stretchable
    space, so that a line can be filled without an overfull box) and at every
    lower-case/upper-case boundary inside a key.
    """
    def one(m):
        keys = []
        for k in m.group(1).split(","):
            k = re.sub(r"(?<=[a-z])(?=[A-Z])", r"\\allowbreak ", k)
            keys.append(k)
        return r"\cite{" + (r",\hspace{0pt plus .25em}\allowbreak ").join(keys) + "}"
    return re.sub(r"\\cite\{([^}]*)\}", one, text)


def main(old_path, new_path, out_path):
    old, new = paragraphs(old_path), paragraphs(new_path)
    pairs = align(old, new)
    is_moved = moved(pairs)
    stats = {"equal": 0, "removed": 0, "added": 0}

    # first pass: the diff paragraphs, in the order of the later revision
    diff_paras = []
    for a, b in pairs:
        if a == 0 and b == 0:           # \section{...}\label{...}
            continue
        if a is not None and b is not None:
            if (a, b) in is_moved:
                diff_paras.append(r"\textcolor{blue}{\textbf{[Paragraph moved from round 3, position "
                                  + str(a + 1) + r".]}}")
            diff_paras.append(diff_tokens(old[a].split(), new[b].split(), stats))
        elif a is None:
            diff_paras.append(r"\textcolor{blue}{\textbf{[New paragraph.]} " +
                              " ".join(r"\textbf{" + escape(t) + "}" for t in new[b].split()) + "}")
            stats["added"] += len(new[b].split())
        else:
            diff_paras.append(r"\textcolor{red}{\sout{[Paragraph removed.]} " +
                              " ".join(r"\sout{" + escape(t) + "}" for t in old[a].split()) + "}")
            stats["removed"] += len(old[a].split())
        diff_paras.append("")

    body = []
    body.append(r"\section*{Round 3 (approved, commit 9095a5b) versus the final revision}")
    body.append(r"Deleted words are \textcolor{red}{\sout{struck through in red}}; added words are "
                r"\textcolor{blue}{\textbf{bold blue}}. Nothing else is changed: this is the "
                r"complete diff of \texttt{sections/sec01\_intro.tex} between the two revisions. "
                r"Citation keys are printed in brackets because this document has no reference "
                r"list; the set of keys is the same in both revisions.")
    body.append(r"\begin{itemize}\setlength{\itemsep}{0.3ex}")
    body.append(r"\item Paragraph alignment (round 3 $\rightarrow$ final): " +
                ", ".join(
                    (f"{a + 1} " + r"$\rightarrow$" + f" {b + 1}" + (" (moved)" if (a, b) in is_moved else "")
                     if a is not None and b is not None
                     else (f"final {b + 1} added" if a is None else f"round 3 {a + 1} removed"))
                    for a, b in pairs if not (a == 0 and b == 0)) + ".")
    body.append(rf"\item Whitespace-separated tokens (inline mathematics counted as one token): "
                rf"{stats['equal']} unchanged, {stats['added']} added, {stats['removed']} removed.")
    body.append(r"\end{itemize}")
    body.extend(diff_paras)
    body.append(r"\bigskip")
    body.append(r"\section*{Round 3 text (commit 9095a5b), unedited}")
    for p in old[1:]:
        body.append(plain(p))
        body.append("")
    body.append(r"\clearpage")
    body.append(r"\section*{Final text, unedited}")
    for p in new[1:]:
        body.append(plain(p))
        body.append("")
    open(out_path, "w", encoding="utf-8").write(breakable_keys("\n".join(body) + "\n"))
    print(f"  diff fragment written: {out_path} "
          f"({stats['equal']} tokens unchanged, {stats['added']} added, {stats['removed']} removed)")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])
