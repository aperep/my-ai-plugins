# Test status

On 2026-08-26, package `math-writing` 0.3.12 passed JSON parsing, the skill
validator, and both Claude marketplace and plugin validators. The skill
validator ran on an exact temporary copy without the repository-only
`reviewed:` stamp, which that validator does not accept. The package installed
locally in Codex as version 0.3.12.

On 2026-09-19, the review mirror moved to the standard
`metadata.reviewed` field, so portable validators no longer need that
workaround.

The behavioral cases in `triggers.md` still need a fresh-context test. No model
behavior is claimed here; the Stasenko pass records the baseline failure.

On 2026-12-16, `bash check-xelatex.sh` reproduced the expected pdfLaTeX failure
on a `fontspec` diff and produced all three PDFs with XeLaTeX. The fixture
isolates the build recipe; it does not exercise skill routing or AI copyediting.
