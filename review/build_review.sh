#!/bin/bash
# ============================================================================
# Stage-1 review build (final author-requested expansion).  Produces, inside
# review/:
#   Introduction_OLD.pdf         exact Introduction at the baseline commit
#   Introduction_NEW.pdf         final revised Introduction, identical styling
#   Introduction_COMPARE.pdf     baseline text, final text, corrections applied
#   Introduction_R3_vs_Final.pdf word-level diff of round 3 (approved) and final
#   Manuscript_OLD.pdf           full baseline manuscript
#   Manuscript_NEW_Stage1.pdf    full manuscript, ONLY sec01_intro.tex changed
# Baseline, round 3 and the final revision are built with the same TeX
# distribution, class file, fonts, margins and bibliography tool, and with a
# fixed SOURCE_DATE_EPOCH so that the running footer date and the PDF
# timestamps are deterministic.  No font size, margin, line spacing or
# paragraph spacing is changed anywhere: the preamble is copied verbatim from
# 02_Blinded_Manuscript_IJES.tex up to \begin{document}.
#
# Toolchain: TinyTeX (TeX Live) at $TINYTEX_ROOT.  Three local additions live
# in $TINYTEX_ROOT/texmf-local and are documented in review/Introduction_Audit.md:
#   tex/latex/elsarticle           elsarticle.cls + elsarticle-num.bst
#   fonts/{tfm,type1}/txfonts      typewriter fonts required by newtx's \path
#   tex/latex/newtx/newtxmath.sty  one-line override for the \Bbbk clash
# The manuscript sources themselves are never modified by the build.
# ============================================================================
set -u
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BASE_SHA="eed5c8a6ddb3a26d36bbf17a49592c59a9f06231"
R3_SHA="9095a5b071e5fcdc161e930ab16ef8998640638e"
OUT="$REPO/review"
B="$REPO/review/build"
T="$REPO/review/tools"
TINYTEX_ROOT="${TINYTEX_ROOT:-/tmp/tiny/ei1039-uji-master/.TinyTeX}"
PDFTOOLS="${PDFTOOLS:-/tmp/pdftools}"
export PATH="$TINYTEX_ROOT/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1796749520}"   # 2026-12-08T17:05:20Z
export FORCE_SOURCE_DATE=1
mkdir -p "$B/old" "$B/r3" "$B/new" "$B/cmp" "$B/r3cmp"

echo "---- toolchain ----"
echo "  $(pdflatex --version | head -1)"
echo "  $(bibtex --version | head -1)"
echo "  TINYTEX_ROOT    = $TINYTEX_ROOT"
echo "  elsarticle.cls  = $(kpsewhich elsarticle.cls)"
echo "  newtxmath.sty   = $(kpsewhich newtxmath.sty)"
echo "  t1xtt.tfm       = $(kpsewhich t1xtt.tfm)"
echo "  SOURCE_DATE_EPOCH = $SOURCE_DATE_EPOCH ($(date -u -d "@$SOURCE_DATE_EPOCH" '+%Y-%m-%dT%H:%M:%SZ'))"

# ---- extract the baseline and round-3 Introductions straight out of git ----
cd "$REPO"
git show "$BASE_SHA:sections/sec01_intro.tex" > "$B/intro_old.tex"
git show "$R3_SHA:sections/sec01_intro.tex"   > "$B/intro_r3.tex"
cp sections/sec01_intro.tex                   "$B/intro_new.tex"
if ! diff -q "$B/intro_old.tex" "$B/intro_new.tex" >/dev/null; then
  echo "OK: Introduction differs from baseline"
else
  echo "WARNING: Introduction identical to baseline"; fi
if ! diff -q "$B/intro_r3.tex" "$B/intro_new.tex" >/dev/null; then
  echo "OK: Introduction differs from the approved round 3"
else
  echo "WARNING: Introduction identical to round 3"; fi

# ---- preamble is copied from 02_Blinded_Manuscript_IJES.tex up to \begin{document}
sed -n '1,/^\\begin{document}/p' 02_Blinded_Manuscript_IJES.tex | sed '$d' > "$B/preamble.tex"

compile () {   # $1 = directory, $2 = jobname, $3 = display name
  local d="$1" j="$2" name="$3" rc=0
  ( cd "$d" \
    && pdflatex -interaction=nonstopmode "$j.tex" > p1.log 2>&1 \
    && { if grep -q '\\bibdata' "$j.aux"; then bibtex "$j" > bib.log 2>&1; fi; } \
    && pdflatex -interaction=nonstopmode "$j.tex" > p2.log 2>&1 \
    && pdflatex -interaction=nonstopmode "$j.tex" > p3.log 2>&1 ) || rc=$?
  local log="$d/p3.log" err uc ur pages
  err=$(grep -c '^!' "$log")
  uc=$(grep -c 'Citation .* undefined' "$log")
  ur=$(grep -c 'Reference .* undefined' "$log")
  pages=$(grep -o 'Output written on [^ ]* ([0-9]* pages' "$log" | grep -o '([0-9]*' | tr -d '(')
  printf '  %-26s rc=%s errors=%s undefined_citations=%s undefined_references=%s pages=%s\n' \
         "$name" "$rc" "$err" "$uc" "$ur" "${pages:-FAILED}"
}

# ---- standalone Introduction documents ------------------------------------
assemble_standalone () {   # $1 = tag, $2 = title
  python3 - "$B" "$T" "$1" "$2" <<'PYASM'
import os, sys
B, T, tag, title = sys.argv[1:5]
pre  = open(os.path.join(B, 'preamble.tex'), encoding='utf-8').read()
stub = open(os.path.join(T, 'xref_stub.tex'), encoding='utf-8').read()
body = open(os.path.join(B, 'intro_%s.tex' % tag), encoding='utf-8').read()
banner = ("\n\\clearpage\n\\begin{center}\n\\rule{0.55\\textwidth}{0.4pt}\\\\[0.5ex]\n"
          "\\textbf{BIBLIOGRAPHY ONLY} \\quad (\\textit{not part of the Introduction})\n"
          "\\end{center}\n\\vspace{1ex}\n")
doc = (pre + "\\begin{document}\n\\begin{frontmatter}\n\\title{" + title + "}\n"
       "\\end{frontmatter}\n\\let\\cite\\citep\n" + stub + body + banner +
       "\\bibliographystyle{elsarticle-num}\n\\bibliography{references_IJES}\n"
       "\\end{document}\n")
open(os.path.join(B, tag, 'intro.tex'), 'w', encoding='utf-8').write(doc)
PYASM
}

echo "---- builds ----"
for tag in old r3 new; do
  mkdir -p "$B/$tag"; cd "$B/$tag"
  cp "$REPO/references_IJES.bib" .
  ln -sfn "$REPO/figures" figures; ln -sfn "$REPO/tables" tables
done
assemble_standalone old "Introduction, baseline commit eed5c8a"
assemble_standalone r3  "Introduction, round 3 (approved), commit 9095a5b"
assemble_standalone new "Introduction, Stage 1 final revision"
compile "$B/old" intro Introduction_OLD
compile "$B/r3"  intro Introduction_R3_reference
compile "$B/new" intro Introduction_NEW

# ---- the comparison document ----------------------------------------------
cd "$B/cmp"
cp "$REPO/references_IJES.bib" .
ln -sfn "$REPO/figures" figures; ln -sfn "$REPO/tables" tables
python3 - "$B" "$T" <<'PYCMP'
import os, sys
B, T = sys.argv[1:3]
pre  = open(os.path.join(B, 'preamble.tex'), encoding='utf-8').read()
stub = open(os.path.join(T, 'xref_stub.tex'), encoding='utf-8').read()
body = open(os.path.join(T, 'cmp_body.tex'), encoding='utf-8').read()
old  = open(os.path.join(B, 'intro_old.tex'), encoding='utf-8').read()
new  = open(os.path.join(B, 'intro_new.tex'), encoding='utf-8').read()
old  = old.replace(r'\label{sec:intro}', r'\label{sec:intro:oldcopy}')
def sub(text, key, val):
    # placeholders are also named in the comment header of cmp_body.tex;
    # never expand them inside a comment line.
    return "\n".join(l if l.lstrip().startswith('%') else l.replace(key, val)
                     for l in text.split("\n"))
body = sub(sub(sub(body, r'\XREFSTUB', stub), r'\OLDINTRO', old), r'\NEWINTRO', new)
# elsarticle does not load the verbatim package; the comparison document reads
# the captured cross-check output verbatim.  The preamble extracted by sed ends
# just before \begin{document}, so the package is inserted after \documentclass.
if '\\usepackage{verbatim}' not in pre:
    lines = pre.split('\n')
    for i, line in enumerate(lines):
        if line.startswith('\\documentclass'):
            lines.insert(i + 1, '\\usepackage{verbatim}')
            break
    pre = '\n'.join(lines)
open(os.path.join(B, 'cmp', 'cmp.tex'), 'w', encoding='utf-8').write(
    pre + "\\begin{document}\n" + body + "\n\\end{document}\n")
PYCMP
compile "$B/cmp" cmp Introduction_COMPARE

# ---- round 3 versus final, word-level diff ---------------------------------
cd "$B/r3cmp"
ln -sfn "$REPO/figures" figures; ln -sfn "$REPO/tables" tables
python3 "$T/diff_intro.py" "$B/intro_r3.tex" "$B/intro_new.tex" "$B/r3cmp/diff_body.tex"
python3 - "$B" "$T" <<'PYDIF'
import os, sys
B, T = sys.argv[1:3]
pre  = open(os.path.join(B, 'preamble.tex'), encoding='utf-8').read()
stub = open(os.path.join(T, 'xref_stub.tex'), encoding='utf-8').read()
body = open(os.path.join(B, 'r3cmp', 'diff_body.tex'), encoding='utf-8').read()
lines = pre.split('\n')
for i, line in enumerate(lines):
    if line.startswith('\\documentclass'):
        lines.insert(i + 1, '\\usepackage[normalem]{ulem}')   # \sout for deletions
        break
pre = '\n'.join(lines)
# No reference list in this document: citation keys are printed in brackets.
doc = (pre + "\\begin{document}\n\\begin{frontmatter}\n"
       "\\title{Introduction: round 3 (approved) versus the final revision}\n"
       "\\end{frontmatter}\n\\let\\cite\\citep\n"
       "\\renewcommand{\\cite}[1]{\\texttt{\\small[#1]}}\n" + stub + body + "\\end{document}\n")
open(os.path.join(B, 'r3cmp', 'diff.tex'), 'w', encoding='utf-8').write(doc)
PYDIF
compile "$B/r3cmp" diff Introduction_R3_vs_Final

# ---- full manuscripts ------------------------------------------------------
build_manuscript () {   # $1 = tag, $2 = source tree, $3 = display name
  mkdir -p "$B/$1"; cd "$B/$1"
  rm -rf sections figures tables references_IJES.bib 02_Blinded_Manuscript_IJES.tex
  cp -r "$2"/sections "$2"/figures "$2"/tables .
  cp "$2"/references_IJES.bib "$2"/02_Blinded_Manuscript_IJES.tex .
  compile "$B/$1" 02_Blinded_Manuscript_IJES "$3"
}
rm -rf "$B/basesrc"; mkdir -p "$B/basesrc"
cd "$REPO"; git archive "$BASE_SHA" | tar -x -C "$B/basesrc"
build_manuscript old_ms "$B/basesrc" Manuscript_OLD
build_manuscript new_ms "$REPO"      Manuscript_NEW_Stage1

# ---- collect ---------------------------------------------------------------
cp "$B/old/intro.pdf"   "$OUT/Introduction_OLD.pdf"
cp "$B/new/intro.pdf"   "$OUT/Introduction_NEW.pdf"
cp "$B/cmp/cmp.pdf"     "$OUT/Introduction_COMPARE.pdf"
cp "$B/r3cmp/diff.pdf"  "$OUT/Introduction_R3_vs_Final.pdf"
cp "$B/old_ms/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_OLD.pdf"
cp "$B/new_ms/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_NEW_Stage1.pdf"

# ---- verification ----------------------------------------------------------
echo ""
cd "$REPO"
PYTHONPATH="$PDFTOOLS" python3 "$T/verify_pdf.py" "$REPO"
vrc=$?

echo "  source identity:"
if cmp -s sections/sec01_intro.tex review/build/intro_new.tex; then
  echo "    build/intro_new.tex is byte-identical to sections/sec01_intro.tex"
  echo "    sha256 $(sha256sum sections/sec01_intro.tex | cut -c1-32)"
else
  echo "    MISMATCH between committed source and built source"; vrc=1
fi

echo "  word count (same counter for baseline, round 3 and revision):"
python3 "$T/wordcount.py" review/build/intro_old.tex review/build/intro_r3.tex \
    sections/sec01_intro.tex | sed 's/^/    /'

echo "  compiled Introduction length, heading to end of the last paragraph:"
PYTHONPATH="$PDFTOOLS" python3 "$T/measure_intro.py" \
    review/Manuscript_OLD.pdf review/build/r3/intro.pdf \
    review/Manuscript_NEW_Stage1.pdf review/Introduction_NEW.pdf | sed 's/^/    /'

echo "---- deliverables ----"
( cd "$OUT" && sha256sum Introduction_OLD.pdf Introduction_NEW.pdf \
    Introduction_COMPARE.pdf Introduction_R3_vs_Final.pdf \
    Manuscript_OLD.pdf Manuscript_NEW_Stage1.pdf \
    | sed 's/^/  /' )
exit $vrc
