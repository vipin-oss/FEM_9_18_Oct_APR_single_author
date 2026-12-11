#!/usr/bin/env python3
"""Canonical prose-word counter for the Stage-1 Introduction review.

Method (identical for baseline and revision, as required by R2/C1):

  1. strip ``%`` comments (unescaped);
  2. strip ``$...$``, ``$$...$$``, ``\\[...\\]`` and the display environments
     ``equation``, ``align``, ``gather``, ``multline``, ``eqnarray`` so that
     mathematics does not inflate the count;
  3. drop the ``\\section{...}`` heading argument (the section title is not
     body prose), then strip command *names* but keep brace-group content, so
     ``\\cite{key}`` contributes its key and ``Section~\\ref{sec:continuum}``
     contributes two tokens;
  4. split on whitespace and count tokens containing a letter or a digit.

Usage:  python3 wordcount.py FILE [FILE ...]
"""
import re
import sys

DISPLAY_ENVS = ("equation", "align", "gather", "multline", "eqnarray",
                "flalign", "alignat")


def strip_comments(text):
    return re.sub(r"(?<!\\)%.*", "", text)


def strip_math(text):
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    for env in DISPLAY_ENVS:
        text = re.sub(r"\\begin\{" + env + r"\*?\}.*?\\end\{" + env + r"\*?\}",
                      " ", text, flags=re.S)
    text = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", " ", text, flags=re.S)
    return text


def prose_tokens(text):
    text = strip_comments(text)
    text = re.sub(r"\\section\*?\{[^}]*\}", " ", text)   # heading is not body prose
    text = strip_math(text)
    text = re.sub(r"\\[A-Za-z@]+\*?", " ", text)      # command names
    text = re.sub(r"\\[^A-Za-z@]", " ", text)         # \, \; \! \& \% ...
    text = re.sub(r"[{}~]", " ", text)
    return [t for t in text.split() if re.search(r"[A-Za-z0-9]", t)]


def citation_keys(text):
    text = strip_comments(text)
    keys = []
    for m in re.finditer(r"\\cite[a-zA-Z]*\s*(?:\[[^\]]*\])*\s*\{([^}]*)\}", text):
        for k in m.group(1).split(","):
            k = k.strip()
            if k:
                keys.append(k)
    return keys


def main(paths):
    for path in paths:
        text = open(path, encoding="utf-8", errors="replace").read()
        tokens = prose_tokens(text)
        keys = citation_keys(text)
        print(f"{path}")
        print(f"  prose_words    = {len(tokens)}")
        print(f"  distinct_keys  = {len(set(keys))}")
        print(f"  cite_instances = {len(keys)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
