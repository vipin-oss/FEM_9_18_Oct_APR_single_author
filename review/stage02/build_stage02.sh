#!/bin/bash
# ============================================================================
# Stage-2 review build.  Produces six PDFs inside review/stage02/:
#   1. Manuscript_NEW_Stage2.pdf  full manuscript, ONLY sections/sec02_continuum.tex changed
#   2. S02_Section2_Revision.pdf  revision record
#   3. S02_Dependency_Map.pdf     dependency map
#   4. S02_Key_Results.pdf        exact numerical results
#   5. S02_Downstream_Items.pdf   S07/S08 findings outside Section 2
#   6. S02_Build_Record.pdf       this build's record
# Manuscript sources are never modified by the build.  Record PDFs are rendered
# from the five markdown records with a minimal markdown->LaTeX converter and
# compiled with the same pdflatex as the manuscript.
#
# Toolchain: TinyTeX (TeX Live 2024) at $TINYTEX_ROOT, fixed SOURCE_DATE_EPOCH
# for deterministic PDF timestamps and running-footer date.
# ============================================================================
set -u
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # .../review/stage02
REPO="$(cd "$SCRIPT_DIR/../.." && pwd)"                      # repository root
OUT="$SCRIPT_DIR"
B="$OUT/build"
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
  local d="$1" j="$2" name="$3" rc=0
  ( cd "$d" \
    && pdflatex -interaction=nonstopmode "$j.tex" > p1.log 2>&1 \
    && { if grep -q '\\bibdata' "$j.aux" 2>/dev/null; then bibtex "$j" > bib.log 2>&1; fi; } \
    && pdflatex -interaction=nonstopmode "$j.tex" > p2.log 2>&1 \
    && pdflatex -interaction=nonstopmode "$j.tex" > p3.log 2>&1 ) || rc=$?
  local log="$d/p3.log" err uc ur pages
  err=$(grep -c '^!' "$log" 2>/dev/null); err=${err:-0}
  uc=$(grep -c 'Citation .* undefined' "$log" 2>/dev/null); uc=${uc:-0}
  ur=$(grep -c 'Reference .* undefined' "$log" 2>/dev/null); ur=${ur:-0}
  pages=$(grep -o 'Output written on [^ ]* ([0-9]* page' "$log" 2>/dev/null | grep -o '([0-9]*' | tr -d '(')
  printf '  %-26s rc=%s errors=%s undefined_citations=%s undefined_references=%s pages=%s\n' \
         "$name" "$rc" "$err" "$uc" "$ur" "${pages:-FAILED}"
  if [ "$rc" != 0 ] || [ "$err" != 0 ] || [ "$uc" != 0 ] || [ "$ur" != 0 ]; then
    failures="$failures $name"
    return 1
  fi
  return 0
}

echo "---- build: manuscript (only sections/sec02_continuum.tex changed) ----"
rm -rf "$B/ms"; mkdir -p "$B/ms"
cd "$REPO"
cp -r sections figures tables "$B/ms"/
cp references_IJES.bib 02_Blinded_Manuscript_IJES.tex "$B/ms"/
compile "$B/ms" 02_Blinded_Manuscript_IJES Manuscript_NEW_Stage2
cp "$B/ms/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_NEW_Stage2.pdf"
cp "$B/ms/02_Blinded_Manuscript_IJES.pdf" "$REPO/review/Manuscript_NEW_Stage2.pdf"
if ! cmp -s "$REPO/sections/sec02_continuum.tex" "$B/ms/sections/sec02_continuum.tex"; then
  echo "  ERROR: built sec02 source differs from committed source"; failures="$failures sec02-identity"
fi

echo "---- build: five markdown records ----"
for rec in S02_Section2_Revision S02_Dependency_Map S02_Key_Results S02_Downstream_Items S02_Build_Record; do
  rm -rf "$B/$rec"; mkdir -p "$B/$rec"
  cd "$B/$rec"
  python3 - "$OUT/$rec.md" "$B/$rec/rec.tex" <<'PYCONV'
import sys, re

md_path, tex_path = sys.argv[1], sys.argv[2]
text = open(md_path, encoding='utf-8').read()

UNI = {
    '\u2014': '---',   # em dash
    '\u2013': '--',    # en dash
    '\u2192': '->',    # right arrow
    '\u2190': '<-',
    '\u2248': '~=',    # approx
    '\u2260': '/=',
    '\u2212': '-',     # minus sign
    '\u00b0': 'deg',
    '\u00d7': 'x',
    '\u221a': 'sqrt',
    '\u2026': '...',
    '\u2019': "'", '\u2018': "'",
    '\u201c': '"', '\u201d': '"',
    '\u03b8': 'theta', '\u03c6': 'phi', '\u03c9': 'omega',
    '\u03bb': 'lambda', '\u03bc': 'mu', '\u03c3': 'sigma', '\u03c4': 'tau', '\u03c1': 'rho',
    '\u0394': 'Delta', '\u0393': 'Gamma',
    '\u2202': 'd',
    '\u27e6': '<<', '\u27e7': '>>',
    '\u2081': '1', '\u2082': '2', '\u2083': '3',
    '\u00b2': '(2)', '\u00b3': '(3)',
}
def map_uni(s):
    for k, v in UNI.items():
        s = s.replace(k, v)
    return s

CODE_ESC = {'\\': r'\textbackslash{}', '^': r'\textasciicircum{}', '_': r'\_',
            '{': r'\{', '}': r'\}', '&': r'\&', '%': r'\%', '#': r'\#',
            '$': r'\$', '~': r'\textasciitilde{}'}
def esc_code(s):
    s = map_uni(s)
    for k, v in CODE_ESC.items():
        s = s.replace(k, v)
    return s

PROSE_ESC = {'&': r'\&', '%': r'\%', '_': r'\_', '{': r'\{', '}': r'\}',
             '#': r'\#', '$': r'\$', '^': r'\textasciicircum{}'}
def esc_prose(s):
    s = map_uni(s)
    for k, v in PROSE_ESC.items():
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
table_rows = []

def flush_itemize():
    global in_itemize
    if in_itemize:
        out.append('\\end{itemize}')
        in_itemize = False

def flush_table():
    global in_table, table_rows
    if in_table and table_rows:
        ncol = max(len(r) for r in table_rows)
        out.append('\\begin{tabular}{' + 'l' * ncol + '}')
        out.append('\\hline')
        for ri, row in enumerate(table_rows):
            cells = [inline(c.strip()) for c in row]
            out.append(' ' + ' & '.join(cells) + ' \\\\')
            if ri == 0:
                out.append('\\hline')
        out.append('\\hline')
        out.append('\\end{tabular}')
    in_table = False
    table_rows = []

for ln in lines:
    m = re.match(r'^(#{1,3})\s+(.+)$', ln)
    if m:
        flush_itemize(); flush_table()
        level = len(m.group(1))
        title = inline(m.group(2).strip())
        cmd = {1: '\\section*', 2: '\\subsection*', 3: '\\subsubsection*'}[level]
        out.append(cmd + '{' + title + '}')
        continue
    if ln.strip() == '':
        flush_itemize(); flush_table()
        out.append('')
        continue
    m = re.match(r'^-\s+(.+)$', ln)
    if m:
        if not in_itemize:
            out.append('\\begin{itemize}')
            in_itemize = True
        out.append('\\item ' + inline(m.group(1)))
        continue
    if ln.strip().startswith('|'):
        cells = [c for c in ln.strip().strip('|').split('|')]
        table_rows.append(cells)
        continue
    flush_itemize(); flush_table()
    s = ln.strip()
    if s:
        out.append('')
        out.append(inline(s))
        out.append('')
flush_itemize(); flush_table()
body = '\n'.join(out)

preamble = '\\documentclass[a4paper,11pt]{article}\n' \
           '\\usepackage[T1]{fontenc}\n' \
           '\\usepackage[a4paper,margin=1in]{geometry}\n' \
           '\\usepackage{newtxtext,newtxmath}\n' \
           '\\usepackage{amsmath,amssymb}\n' \
           '\\usepackage{booktabs}\n' \
           '\\usepackage{microtype}\n' \
           '\\usepackage{url}\n' \
           '\\begin{document}\n'
doc = preamble + body + '\n\\end{document}\n'
open(tex_path, 'w', encoding='utf-8').write(doc)
print('  converter: ' + md_path + ' -> ' + tex_path)
PYCONV
  compile "$B/$rec" rec "$rec"
  cp "$B/$rec/rec.pdf" "$OUT/$rec.pdf"
done

echo "---- deliverables ----"
( cd "$OUT" && sha256sum Manuscript_NEW_Stage2.pdf \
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