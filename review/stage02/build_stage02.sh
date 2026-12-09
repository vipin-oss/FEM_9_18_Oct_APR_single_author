#!/bin/bash
# ============================================================================
# Stage-2 review build.  Produces review PDFs for the Section 2 revision:
#   Manuscript/Section 2 OLD  -> approved commit ba08d1e (main = eed5c8a)
#   Manuscript/Section 2 NEW  -> working tree (commit 6e8b13a)
#   Comparison PDF            -> complete old vs revised mathematical formulation
#   Stage records             -> S02_* and new audit records as PDFs
# Manuscript sources are never modified by the build.  Record PDFs are rendered
# from markdown records with a minimal markdown->LaTeX converter and compiled
# with the same pdflatex as the manuscript.
#
# Toolchain: TinyTeX (TeX Live 2024) at $TINYTEX_ROOT, fixed SOURCE_DATE_EPOCH
# for deterministic PDF timestamps and running-footer date.
# ============================================================================
set -u
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # .../review/stage02
REPO="$(cd "$SCRIPT_DIR/../.." && pwd)"                      # repository root
OUT="$SCRIPT_DIR"
B="$OUT/build"
OLD_SHA="ba08d1ea91c705c77f78c19494c717b9b9cbe097"
TINYTEX_ROOT="${TINYTEX_ROOT:-/tmp/tiny/ei1039-uji-master/.TinyTeX}"
export PATH="$TINYTEX_ROOT/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1796749520}"   # 2026-12-08T17:05:20Z
export FORCE_SOURCE_DATE=1
mkdir -p "$B"
failures=""

echo "---- toolchain ----"
echo "  $(pdflatex --version | head -1)"
echo "  bibtex:          $(bibtex --version | head -1)"
echo "  TINYTEX_ROOT     = $TINYTEX_ROOT"
echo "  elsarticle.cls   = $(kpsewhich elsarticle.cls)"
echo "  SOURCE_DATE_EPOCH= $SOURCE_DATE_EPOCH ($(date -u -d "@$SOURCE_DATE_EPOCH" '+%Y-%m-%dT%H:%M:%SZ'))"

compile () {   # $1 = directory, $2 = jobname, $3 = display name
  local d="$1" j="$2" name="$3"
  local p1rc=0 bibrc=0 p2rc=0 p3rc=0
  ( cd "$d" \
    && pdflatex -interaction=nonstopmode "$j.tex" > p1.log 2>&1 ) || p1rc=$?
  if grep -q '\\bibdata' "$d/$j.aux" 2>/dev/null; then
    ( cd "$d" && bibtex "$j" > bib.log 2>&1 ) || bibrc=$?
  fi
  ( cd "$d" && pdflatex -interaction=nonstopmode "$j.tex" > p2.log 2>&1 ) || p2rc=$?
  ( cd "$d" && pdflatex -interaction=nonstopmode "$j.tex" > p3.log 2>&1 ) || p3rc=$?
  local log="$d/p3.log" err uc ur pages
  err=$(grep -c '^!' "$log" 2>/dev/null); err=${err:-0}
  uc=$(grep -c 'Citation .* undefined' "$log" 2>/dev/null); uc=${uc:-0}
  ur=$(grep -c 'Reference .* undefined' "$log" 2>/dev/null); ur=${ur:-0}
  pages=$(grep -o 'Output written on [^ ]* ([0-9]* page' "$log" 2>/dev/null | grep -o '([0-9]*' | tr -d '(')
  printf '  %-28s p1=%s bib=%s p2=%s p3=%s errors=%s undef_cit=%s undef_ref=%s pages=%s\n' \
         "$name" "$p1rc" "$bibrc" "$p2rc" "$p3rc" "$err" "$uc" "$ur" "${pages:-FAILED}"
  if [ "$err" != 0 ] || [ "$uc" != 0 ] || [ "$ur" != 0 ]; then
    failures="$failures $name"
    return 1
  fi
  return 0
}

# ------------------------------------------------------------------
# Helper: extract Section 2 (sec02_continuum.tex) from a source tree
# ------------------------------------------------------------------
extract_sec02 () {   # $1 = source dir, $2 = output tex path
  local src="$1" out="$2"
  cp "$src/sections/sec02_continuum.tex" "$out"
}

# ------------------------------------------------------------------
# 1. Full manuscripts: OLD (ba08d1e) and NEW (working tree)
# ------------------------------------------------------------------
echo "---- build: full manuscript OLD (commit $OLD_SHA) ----"
rm -rf "$B/ms_old"; mkdir -p "$B/ms_old"
cd "$REPO"; git archive "$OLD_SHA" | tar -x -C "$B/ms_old"
compile "$B/ms_old" 02_Blinded_Manuscript_IJES Manuscript_OLD_Stage2
cp "$B/ms_old/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_OLD_Stage2.pdf"

echo "---- build: full manuscript NEW (working tree) ----"
rm -rf "$B/ms_new"; mkdir -p "$B/ms_new"
cp -r "$REPO/sections" "$REPO/figures" "$REPO/tables" "$B/ms_new"/
cp "$REPO/references_IJES.bib" "$REPO/02_Blinded_Manuscript_IJES.tex" "$B/ms_new"/
compile "$B/ms_new" 02_Blinded_Manuscript_IJES Manuscript_NEW_Stage2
cp "$B/ms_new/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_NEW_Stage2.pdf"
cp "$B/ms_new/02_Blinded_Manuscript_IJES.pdf" "$REPO/review/Manuscript_NEW_Stage2.pdf"
if ! cmp -s "$REPO/sections/sec02_continuum.tex" "$B/ms_new/sections/sec02_continuum.tex"; then
  echo "  ERROR: built sec02 source differs from committed source"; failures="$failures sec02-identity"
fi

# ------------------------------------------------------------------
# 2. Standalone Section 2 PDFs: OLD and NEW
# ------------------------------------------------------------------
echo "---- build: standalone Section 2 OLD ----"
rm -rf "$B/sec2_old"; mkdir -p "$B/sec2_old"
extract_sec02 "$B/ms_old" "$B/sec2_old/sec2.tex"
cp "$REPO/references_IJES.bib" "$B/sec2_old/references_IJES.bib"
cp -r "$REPO/figures" "$B/sec2_old/figures"
cat > "$B/sec2_old/preamble.tex" <<'PREP'
\documentclass[a4paper,11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[a4paper,margin=1in]{geometry}
\usepackage{newtxtext,newtxmath}
\usepackage{amsmath,amssymb}
\usepackage{bm}
\usepackage{booktabs}
\usepackage{microtype}
\usepackage{url}
\usepackage{graphicx}
\usepackage{enumitem}
\newcommand{\bmx}{\bm{x}}
\newcommand{\bmk}{\bm{k}}
\newcommand{\bmu}{\bm{u}}
\newcommand{\bmv}{\bm{v}}
\newcommand{\bmK}{\bm{K}}
\newcommand{\bmM}{\bm{M}}
\newcommand{\bmB}{\bm{B}}
\newcommand{\bmR}{\bm{R}}
\newcommand{\bmT}{\bm{T}}
\newcommand{\bmC}{\bm{C}}
\newcommand{\barw}{\bar{\omega}}
\newcommand{\bark}{\bar{k}}
\newcommand{\ellbar}{\bar{\ell}_{\mathrm{i}}}
\newcommand{\dif}{\mathrm{d}}
\newcommand{\iu}{\mathrm{i}}
\newcommand{\tablebodyfont}{\small}
\newcommand{\bmhead}[1]{\subsection*{#1}}
\begin{document}
PREP
cat > "$B/sec2_old/postamble.tex" <<'POST'
\bibliographystyle{elsarticle-num}
\bibliography{references_IJES}
\label{app:asymptotics}
\end{document}
POST
cat "$B/sec2_old/preamble.tex" "$B/sec2_old/sec2.tex" "$B/sec2_old/postamble.tex" > "$B/sec2_old/sec2_old.tex"
compile "$B/sec2_old" sec2_old Section2_OLD
cp "$B/sec2_old/sec2_old.pdf" "$OUT/Section2_OLD.pdf"

echo "---- build: standalone Section 2 NEW ----"
rm -rf "$B/sec2_new"; mkdir -p "$B/sec2_new"
extract_sec02 "$REPO" "$B/sec2_new/sec2.tex"
cp "$REPO/references_IJES.bib" "$B/sec2_new/references_IJES.bib"
cp -r "$REPO/figures" "$B/sec2_new/figures"
cat > "$B/sec2_new/preamble.tex" <<'PREP'
\documentclass[a4paper,11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[a4paper,margin=1in]{geometry}
\usepackage{newtxtext,newtxmath}
\usepackage{amsmath,amssymb}
\usepackage{bm}
\usepackage{booktabs}
\usepackage{microtype}
\usepackage{url}
\usepackage{graphicx}
\usepackage{enumitem}
\newcommand{\bmx}{\bm{x}}
\newcommand{\bmk}{\bm{k}}
\newcommand{\bmu}{\bm{u}}
\newcommand{\bmv}{\bm{v}}
\newcommand{\bmK}{\bm{K}}
\newcommand{\bmM}{\bm{M}}
\newcommand{\bmB}{\bm{B}}
\newcommand{\bmR}{\bm{R}}
\newcommand{\bmT}{\bm{T}}
\newcommand{\bmC}{\bm{C}}
\newcommand{\barw}{\bar{\omega}}
\newcommand{\bark}{\bar{k}}
\newcommand{\ellbar}{\bar{\ell}_{\mathrm{i}}}
\newcommand{\dif}{\mathrm{d}}
\newcommand{\iu}{\mathrm{i}}
\newcommand{\tablebodyfont}{\small}
\newcommand{\bmhead}[1]{\subsection*{#1}}
\begin{document}
PREP
cat > "$B/sec2_new/postamble.tex" <<'POST'
\bibliographystyle{elsarticle-num}
\bibliography{references_IJES}
\label{app:asymptotics}
\end{document}
POST
cat "$B/sec2_new/preamble.tex" "$B/sec2_new/sec2.tex" "$B/sec2_new/postamble.tex" > "$B/sec2_new/sec2_new.tex"
compile "$B/sec2_new" sec2_new Section2_NEW
cp "$B/sec2_new/sec2_new.pdf" "$OUT/Section2_NEW.pdf"

# ------------------------------------------------------------------
# 3. Comparison PDF: old vs new Section 2 side by side
# ------------------------------------------------------------------
echo "---- build: Section 2 comparison ----"
rm -rf "$B/sec2_cmp"; mkdir -p "$B/sec2_cmp"
python3 - "$B/sec2_old/sec2.tex" "$B/sec2_new/sec2.tex" "$B/sec2_cmp/sec2_compare.tex" <<'PYCONV'
import sys, re
old_path, new_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]

UNI = {
    '\u2014': '---', '\u2013': '--', '\u2192': '->', '\u2190': '<-',
    '\u2248': '~=', '\u2260': '/=', '\u2212': '-', '\u00b0': 'deg',
    '\u00d7': 'x', '\u221a': 'sqrt', '\u2026': '...',
    '\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"',
    '\u03b8': 'theta', '\u03c6': 'phi', '\u03c9': 'omega',
    '\u03bb': 'lambda', '\u03bc': 'mu', '\u03c3': 'sigma', '\u03c4': 'tau', '\u03c1': 'rho',
    '\u0394': 'Delta', '\u0393': 'Gamma',
    '\u2202': 'd', '\u27e6': '<<', '\u27e7': '>>',
    '\u2081': '1', '\u2082': '2', '\u2083': '3',
    '\u00b2': '(2)', '\u00b3': '(3)',
}
CODE_ESC = {'\\': r'\textbackslash{}', '^': r'\textasciicircum{}', '_': r'\_',
            '{': r'\{', '}': r'\}', '&': r'\&', '%': r'\%', '#': r'\#',
            '$': r'\$', '~': r'\textasciitilde{}'}
def map_uni(s):
    for k, v in UNI.items(): s = s.replace(k, v)
    return s
def esc_code(s):
    s = map_uni(s)
    for k, v in CODE_ESC.items(): s = s.replace(k, v)
    return s
def esc_prose(s):
    s = map_uni(s)
    for k, v in {'&': r'\&', '%': r'\%', '_': r'\_', '{': r'\{', '}': r'\}',
                 '#': r'\#', '$': r'\$', '^': r'\textasciicircum{}'}.items():
        s = s.replace(k, v)
    return s

def inline(s):
    parts = re.split(r'(`[^`]*`)', s)
    out = []
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) >= 2:
            out.append('\\texttt{' + esc_code(p[1:-1]) + '}')
        else:
            p = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', p)
            out.append(esc_prose(p))
    return ''.join(out)

def convert(md_text):
    lines = md_text.split('\n')
    out = []
    in_itemize = False
    in_table = False
    rows = []
    def flush_itemize():
        nonlocal in_itemize
        if in_itemize:
            out.append('\\end{itemize}'); in_itemize = False
    def flush_table():
        nonlocal in_table, rows
        if in_table and rows:
            ncol = max(len(r) for r in rows)
            out.append('\\begin{tabular}{' + 'l' * ncol + '}'); out.append('\\hline')
            for ri, row in enumerate(rows):
                cells = [inline(c.strip()) for c in row]
                out.append(' ' + ' & '.join(cells) + ' \\\\')
                if ri == 0: out.append('\\hline')
            out.append('\\hline'); out.append('\\end{tabular}')
        in_table = False; rows = []
    for ln in lines:
        m = re.match(r'^(#{1,3})\s+(.+)$', ln)
        if m:
            flush_itemize(); flush_table()
            level = len(m.group(1))
            cmd = {1: '\\section*', 2: '\\subsection*', 3: '\\subsubsection*'}[level]
            out.append(cmd + '{' + inline(m.group(2).strip()) + '}')
            continue
        if ln.strip() == '':
            flush_itemize(); flush_table(); out.append(''); continue
        m = re.match(r'^-\s+(.+)$', ln)
        if m:
            if not in_itemize: out.append('\\begin{itemize}'); in_itemize = True
            out.append('\\item ' + inline(m.group(1))); continue
        if ln.strip().startswith('|'):
            rows.append([c for c in ln.strip().strip('|').split('|')]); continue
        flush_itemize(); flush_table()
        s = ln.strip()
        if s:
            out.append(''); out.append(inline(s)); out.append('')
    flush_itemize(); flush_table()
    return '\n'.join(out)

old_md = open(old_path, encoding='utf-8').read()
new_md = open(new_path, encoding='utf-8').read()
# These are .tex files, not markdown. Wrap them as verbatim listings instead.
preamble = "\\documentclass[a4paper,11pt]{article}\n" \
           "\\usepackage[T1]{fontenc}\n" \
           "\\usepackage[a4paper,margin=1in]{geometry}\n" \
           "\\usepackage{newtxtext,newtxmath}\n" \
           "\\usepackage{amsmath,amssymb}\n" \
           "\\usepackage{booktabs}\n" \
           "\\usepackage{microtype}\n" \
           "\\usepackage{url}\n" \
           "\\usepackage{verbatim}\n" \
           "\\usepackage{xcolor}\n" \
           "\\usepackage{listings}\n" \
           "\\lstset{basicstyle=\\small\\ttfamily, breaklines=true, columns=fullflexible, xleftmargin=2em}\n" \
           "\\begin{document}\n"

body = ("\\section*{Section 2: OLD (commit $OLD_SHA)}\n"
        "\\begin{verbatim}\n" + old_md + "\\end{verbatim}\n"
        "\\clearpage\n"
        "\\section*{Section 2: NEW (working tree, commit 6e8b13a)}\n"
        "\\begin{verbatim}\n" + new_md + "\\end{verbatim}\n")

doc = preamble + body + "\n\\end{document}\n"
open(out_path, 'w', encoding='utf-8').write(doc)
print('  Section 2 comparison tex written:', out_path)
PYCONV
# Fix the OLD_SHA placeholder in the comparison title
sed -i "s/\\\$OLD_SHA/$OLD_SHA/g" "$B/sec2_cmp/sec2_compare.tex"
compile "$B/sec2_cmp" sec2_compare Section2_COMPARE
cp "$B/sec2_cmp/sec2_compare.pdf" "$OUT/Section2_COMPARE.pdf"

# ------------------------------------------------------------------
# 4. Five markdown records as PDFs
# ------------------------------------------------------------------
echo "---- build: five markdown records ----"
for rec in S02_Section2_Revision S02_Dependency_Map S02_Key_Results S02_Downstream_Items S02_Build_Record; do
  rm -rf "$B/$rec"; mkdir -p "$B/$rec"
  cd "$B/$rec"
  python3 - "$OUT/$rec.md" "$B/$rec/rec.tex" <<'PYCONV'
import sys, re
md_path, tex_path = sys.argv[1], sys.argv[2]
text = open(md_path, encoding='utf-8').read()
UNI = {
    '\u2014': '---', '\u2013': '--', '\u2192': '->', '\u2190': '<-',
    '\u2248': '~=', '\u2260': '/=', '\u2212': '-', '\u00b0': 'deg',
    '\u00d7': 'x', '\u221a': 'sqrt', '\u2026': '...',
    '\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"',
    '\u03b8': 'theta', '\u03c6': 'phi', '\u03c9': 'omega',
    '\u03bb': 'lambda', '\u03bc': 'mu', '\u03c3': 'sigma', '\u03c4': 'tau', '\u03c1': 'rho',
    '\u0394': 'Delta', '\u0393': 'Gamma',
    '\u2202': 'd', '\u27e6': '<<', '\u27e7': '>>',
    '\u2081': '1', '\u2082': '2', '\u2083': '3',
    '\u00b2': '(2)', '\u00b3': '(3)',
}
CODE_ESC = {'\\': r'\textbackslash{}', '^': r'\textasciicircum{}', '_': r'\_',
            '{': r'\{', '}': r'\}', '&': r'\&', '%': r'\%', '#': r'\#',
            '$': r'\$', '~': r'\textasciitilde{}'}
def map_uni(s):
    for k, v in UNI.items(): s = s.replace(k, v)
    return s
def esc_code(s):
    s = map_uni(s)
    for k, v in CODE_ESC.items(): s = s.replace(k, v)
    return s
def esc_prose(s):
    s = map_uni(s)
    for k, v in {'&': r'\&', '%': r'\%', '_': r'\_', '{': r'\{', '}': r'\}',
                 '#': r'\#', '$': r'\$', '^': r'\textasciicircum{}'}.items():
        s = s.replace(k, v)
    return s
def inline(s):
    parts = re.split(r'(`[^`]*`)', s)
    out = []
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) >= 2:
            out.append('\\texttt{' + esc_code(p[1:-1]) + '}')
        else:
            p = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', p)
            out.append(esc_prose(p))
    return ''.join(out)
lines = text.split('\n')
out = []
in_itemize = False
in_table = False
rows = []
def flush_itemize():
    global in_itemize
    if in_itemize:
        out.append('\\end{itemize}'); in_itemize = False
def flush_table():
    global in_table, rows
    if in_table and rows:
        ncol = max(len(r) for r in rows)
        out.append('\\begin{tabular}{' + 'l' * ncol + '}'); out.append('\\hline')
        for ri, row in enumerate(rows):
            cells = [inline(c.strip()) for c in row]
            out.append(' ' + ' & '.join(cells) + ' \\\\')
            if ri == 0: out.append('\\hline')
        out.append('\\hline'); out.append('\\end{tabular}')
    in_table = False; rows = []
for ln in lines:
    m = re.match(r'^(#{1,3})\s+(.+)$', ln)
    if m:
        flush_itemize(); flush_table()
        level = len(m.group(1))
        cmd = {1: '\\section*', 2: '\\subsection*', 3: '\\subsubsection*'}[level]
        out.append(cmd + '{' + inline(m.group(2).strip()) + '}')
        continue
    if ln.strip() == '':
        flush_itemize(); flush_table(); out.append(''); continue
    m = re.match(r'^-\s+(.+)$', ln)
    if m:
        if not in_itemize: out.append('\\begin{itemize}'); in_itemize = True
        out.append('\\item ' + inline(m.group(1))); continue
    if ln.strip().startswith('|'):
        rows.append([c for c in ln.strip().strip('|').split('|')]); continue
    flush_itemize(); flush_table()
    s = ln.strip()
    if s:
        out.append(''); out.append(inline(s)); out.append('')
flush_itemize(); flush_table()
body = '\n'.join(out)
preamble = "\\documentclass[a4paper,11pt]{article}\n" \
           "\\usepackage[T1]{fontenc}\n" \
           "\\usepackage[a4paper,margin=1in]{geometry}\n" \
           "\\usepackage{newtxtext,newtxmath}\n" \
           "\\usepackage{amsmath,amssymb}\n" \
           "\\usepackage{booktabs}\n" \
           "\\usepackage{microtype}\n" \
           "\\usepackage{url}\n" \
           "\\begin{document}\n"
doc = preamble + body + "\n\\end{document}\n"
open(tex_path, 'w', encoding='utf-8').write(doc)
print('  converter: ' + md_path + ' -> ' + tex_path)
PYCONV
  compile "$B/$rec" rec "$rec"
  cp "$B/$rec/rec.pdf" "$OUT/$rec.pdf"
done

# ------------------------------------------------------------------
# Deliverables
# ------------------------------------------------------------------
echo "---- deliverables ----"
( cd "$OUT" && sha256sum Manuscript_OLD_Stage2.pdf Manuscript_NEW_Stage2.pdf \
    Section2_OLD.pdf Section2_NEW.pdf Section2_COMPARE.pdf \
    S02_Section2_Revision.pdf S02_Dependency_Map.pdf S02_Key_Results.pdf \
    S02_Downstream_Items.pdf S02_Build_Record.pdf | sed 's/^/  /' )

echo ""
if [ -z "$failures" ]; then
  echo "Stage-2 build: overall PASS"
  exit 0
else
  echo "Stage-2 build: overall FAIL ($failures)"
  exit 1
fi