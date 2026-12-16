#!/usr/bin/env bash
# Run with: bash check-xelatex.sh
# Needs latexmk, latexdiff, XeLaTeX, pdfLaTeX and fontspec.
set -euo pipefail

tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"

cat > paper.tex <<'TEX'
% !TeX program = xelatex
\documentclass{article}
\usepackage{fontspec}
\begin{document}
So let $D$ be a derivation. Futhermore, put $V=\ker D$.
It follows that $\delta(v)=0$ for every $v\in V$.
\end{document}
TEX
sed 's/Futhermore/Furthermore/' paper.tex > paper-corrected.tex

cat > paper-changes.tex <<'TEX'
\documentclass{article}
\begin{document}
Major issues: 1 (L6).
\begin{itemize}
\item L5 [Applied] [Typo] Futhermore $\to$ Furthermore.
\item L5 [Suggested] [Voice] So $\to$ Thus.
\item L6 [Suggested] [Notation] Confirm whether $\delta$ denotes $D$.
\end{itemize}
\end{document}
TEX

# Use color-only markup to isolate engine selection from the ulem dependency.
latexdiff --type=CFONT paper.tex paper-corrected.tex > paper-diff.tex
grep -Fq '\DIFadd{r}' paper-diff.tex

opts=(-norc -interaction=nonstopmode -halt-on-error)
if latexmk "${opts[@]}" -pdf -outdir=old-build paper-diff.tex > old-build.log 2>&1; then
    echo 'Expected pdfLaTeX to reject the XeLaTeX diff' >&2
    exit 1
fi
grep -Fq 'The fontspec package requires either XeTeX or' old-build.log
echo 'Expected failure: pdfLaTeX rejects the XeLaTeX diff'

for variant in corrected changes diff; do
    if ! latexmk "${opts[@]}" -xelatex -outdir=output "paper-$variant.tex" > "$variant.log" 2>&1; then
        cat "$variant.log" >&2
        exit 1
    fi
    test -s "output/paper-$variant.pdf"
    echo "Built paper-$variant.pdf with XeLaTeX"
done
