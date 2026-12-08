# Review

Goal: {{goal}}

What `analyze` reported:

{{step_output.analyze}}

## What to do

1. Read `{{output_dir}}/analyze.md` — it is the source for this step. Do
   not introduce a figure that is not in it. If it reports a gap, repeat the
   gap; do not fill it in to have something to hand over.
2. Check every territory and figure in `analyze.md` against the tool output it
   quotes. If it quotes no tool output, it cannot ship. List anything
   unsupported, and state whether the analysis can ship.
3. Write `{{output_dir}}/medical_review.docx`.
4. Write each section as its own file first
   (`_review_section_NN_<name>.md`), then assemble with a single
   `exec cat _review_section_*.md > medical_review.docx`. One large write is the
   single most common way this step stalls; several small ones do not.

## Output

Print at least one line of text immediately BEFORE every tool call.

Write `{{output_dir}}/OUTPUT.md` starting with exactly these two lines:

```
STATUS: done
OUTPUT: <one-line summary of medical_review.docx>
```
