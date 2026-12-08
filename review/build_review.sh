#!/bin/bash
# ============================================================================
# Stage-1 review build.  Produces, inside review/:
#   Introduction_OLD.pdf      exact Introduction at the baseline commit
#   Introduction_NEW.pdf      revised Introduction, identical styling
#   Introduction_COMPARE.pdf  side-by-side reading + marked changes
#   Manuscript_OLD.pdf        full baseline manuscript
#   Manuscript_NEW_Stage1.pdf full manuscript, ONLY sec01_intro.tex changed
# Every build uses the same TeX distribution, class file, fonts and margins.
# ============================================================================
set -u
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BASE_SHA="eed5c8a6ddb3a26d36bbf17a49592c59a9f06231"
OUT="$REPO/review"
B="$REPO/review/build"
mkdir -p "$B/old" "$B/new" "$B/cmp"

texenv() {
  export PATH=/tmp/tinytex-full/bin/x86_64-linux:$PATH
  export TEXFORMATS=/tmp/tinytex-full/texmf-var/web2c//
  export TEXMFCNF=/tmp/tinytex-full/texmf-dist/web2c
  export TEXMFCONFIG=/tmp/tinytex-full/texmf-config
  export TEXMFVAR=/tmp/tinytex-full/texmf-var
  export TEXMFHOME=/tmp/tinytex-full/texmf-local
}
texenv

# ---- extract the baseline Introduction straight out of git -----------------
cd "$REPO"
git show "$BASE_SHA:sections/sec01_intro.tex" > "$B/intro_old.tex"
cp sections/sec01_intro.tex                      "$B/intro_new.tex"
if ! diff -q "$B/intro_old.tex" "$B/intro_new.tex" >/dev/null; then
  echo "OK: Introduction differs from baseline"
else
  echo "WARNING: Introduction identical to baseline"; fi

# ---- standalone Introduction documents ------------------------------------
# preamble is copied from 02_Blinded_Manuscript_IJES.tex up to \begin{document}
sed -n '1,/^\\begin{document}/p' 02_Blinded_Manuscript_IJES.tex | sed '$d' > "$B/preamble.tex"

build_standalone () {   # $1 = tag, $2 = body file, $3 = title
  mkdir -p "$B/$1"; cd "$B/$1"
  cp "$REPO/references_IJES.bib" .
  ln -sfn "$REPO/figures" figures; ln -sfn "$REPO/tables" tables
  { cat "$B/preamble.tex"
    printf '\\begin{document}\n\\begin{frontmatter}\n\\title{%s}\n\\end{frontmatter}\n' "$3"
    printf '\\let\\cite\\citep\n'
    cat "$B/xref_stub.tex"
    cat "$2"
    cat <<'BANNER'

\clearpage
\begin{center}
\rule{0.55\textwidth}{0.4pt}\\[0.5ex]
\textbf{BIBLIOGRAPHY ONLY} \quad (\textit{not part of the Introduction})
\end{center}
\vspace{1ex}
BANNER
    printf '\\bibliographystyle{elsarticle-num}\n\\bibliography{references_IJES}\n\\end{document}\n'
  } > intro.tex
  pdflatex -interaction=nonstopmode intro.tex > p1.log 2>&1
  PYTHONPATH=/tmp/pyb python3 - intro <<'PY'
import pybtex.bibtex,re,glob,sys
J=sys.argv[1]; keys=set()
for f in glob.glob('*.aux'):
    for m in re.finditer(r'\\citation\{([^}]*)\}',open(f,errors='replace').read()):
        for k in m.group(1).split(','):
            if k.strip(): keys.add(k.strip())
eng=pybtex.bibtex.BibTeXEngine()
open(J+'.bbl','w').write(eng.format_from_files(['references_IJES.bib'],
    style='/tmp/bst/elsarticle-num',citations=sorted(keys),
    bst_encoding='utf8',output_encoding='utf8'))
PY
  pdflatex -interaction=nonstopmode intro.tex > p2.log 2>&1
  pdflatex -interaction=nonstopmode intro.tex > p3.log 2>&1
  pages=$(grep -o "Output written on [^ ]* ([0-9]* pages" p3.log | grep -o "([0-9]*" | tr -d "(")
  echo "  $1: rc=$? errors=$(grep -c '^!' p3.log) pages=${pages:-FAILED}"
  cd "$B"
}

echo "[1/4] Introduction_OLD"
build_standalone old "$B/intro_old.tex" "Introduction, baseline commit eed5c8a"
echo "[2/4] Introduction_NEW"
build_standalone new "$B/intro_new.tex" "Introduction, Stage 1 revision"

# ---- the comparison document ----------------------------------------------
echo "[3/4] Introduction_COMPARE"
cd "$B/cmp"
cp "$REPO/references_IJES.bib" .
ln -sfn "$REPO/figures" figures; ln -sfn "$REPO/tables" tables
python3 - "$B" <<'PY'
import sys
B=sys.argv[1]
old=open(B+'/intro_old.tex').read()
new=open(B+'/intro_new.tex').read()
body=open(B+'/cmp_body.tex').read()
old=old.replace(r'\label{sec:intro}', r'\label{sec:intro:oldcopy}')
body=body.replace('\\OLDINTRO', old).replace('\\NEWINTRO', new)
open('cmp.tex','w').write(body)
PY
pdflatex -interaction=nonstopmode cmp.tex > p1.log 2>&1
PYTHONPATH=/tmp/pyb python3 - cmp <<'PY'
import pybtex.bibtex,re,glob,sys
J=sys.argv[1]; keys=set()
for f in glob.glob('*.aux'):
    for m in re.finditer(r'\\citation\{([^}]*)\}',open(f,errors='replace').read()):
        for k in m.group(1).split(','):
            if k.strip(): keys.add(k.strip())
eng=pybtex.bibtex.BibTeXEngine()
open(J+'.bbl','w').write(eng.format_from_files(['references_IJES.bib'],
    style='/tmp/bst/elsarticle-num',citations=sorted(keys),
    bst_encoding='utf8',output_encoding='utf8'))
PY
pdflatex -interaction=nonstopmode cmp.tex > p2.log 2>&1
pdflatex -interaction=nonstopmode cmp.tex > p3.log 2>&1
echo "  compare: rc=$? $(grep -c '^!' p3.log) errors"
cd "$B"

# ---- full manuscripts ------------------------------------------------------
build_manuscript () {   # $1 = tag, $2 = source tree
  mkdir -p "$B/$1"; cd "$B/$1"
  rm -rf sections figures tables references_IJES.bib
  cp -r "$2"/sections "$2"/figures "$2"/tables . 
  cp "$2"/references_IJES.bib "$2"/02_Blinded_Manuscript_IJES.tex .
  pdflatex -interaction=nonstopmode 02_Blinded_Manuscript_IJES.tex > p1.log 2>&1
  PYTHONPATH=/tmp/pyb python3 - <<'PY'
import pybtex.bibtex,re,glob
J='02_Blinded_Manuscript_IJES'; keys=set()
for f in glob.glob('*.aux'):
    for m in re.finditer(r'\\citation\{([^}]*)\}',open(f,errors='replace').read()):
        for k in m.group(1).split(','):
            if k.strip(): keys.add(k.strip())
eng=pybtex.bibtex.BibTeXEngine()
open(J+'.bbl','w').write(eng.format_from_files(['references_IJES.bib'],
    style='/tmp/bst/elsarticle-num',citations=sorted(keys),
    bst_encoding='utf8',output_encoding='utf8'))
PY
  pdflatex -interaction=nonstopmode 02_Blinded_Manuscript_IJES.tex > p2.log 2>&1
  rc=0; pdflatex -interaction=nonstopmode 02_Blinded_Manuscript_IJES.tex > p3.log 2>&1 || rc=$?
  pages=$(grep -o "Output written on [^ ]* ([0-9]* pages" p3.log | grep -o "([0-9]*" | tr -d '(')
  echo "  $1: rc=$rc errors=$(grep -c '^!' p3.log) undefinedcites=$(grep -c 'Citation .* undefined' p3.log) pages=$pages"
  cd "$B"
}

echo "[4/4] Manuscript_OLD + Manuscript_NEW_Stage1"
rm -rf "$B/basesrc"; mkdir -p "$B/basesrc"
cd "$REPO"; git archive "$BASE_SHA" | tar -x -C "$B/basesrc"
build_manuscript old_ms "$B/basesrc"
build_manuscript new_ms "$REPO"

# ---- collect ---------------------------------------------------------------
cp "$B/old/intro.pdf"   "$OUT/Introduction_OLD.pdf"
cp "$B/new/intro.pdf"   "$OUT/Introduction_NEW.pdf"
cp "$B/cmp/cmp.pdf"     "$OUT/Introduction_COMPARE.pdf"
cp "$B/old_ms/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_OLD.pdf"
cp "$B/new_ms/02_Blinded_Manuscript_IJES.pdf" "$OUT/Manuscript_NEW_Stage1.pdf"
# ---- verification: text identity and Introduction page ranges ---------------
echo ""
echo "---- verification ----"
cd "$REPO"
PYTHONPATH=/tmp/pdftools python3 review/build/verify_pdf.py

echo "  source identity:"
if diff -q sections/sec01_intro.tex review/build/intro_new.tex >/dev/null; then
  echo "    build/intro_new.tex is byte-identical to sections/sec01_intro.tex"
  echo "    sha256 $(sha256sum sections/sec01_intro.tex | cut -c1-32)"
else
  echo "    MISMATCH between committed source and built source"
fi

echo "---- deliverables ----"
ls -l "$OUT"/*.pdf
