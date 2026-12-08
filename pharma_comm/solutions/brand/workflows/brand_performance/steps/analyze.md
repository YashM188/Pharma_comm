# Analyze

Goal: {{goal}}

## What to do

1. Read `{{metadata_dir}}/catalog.yaml` before querying anything. It is the
   only source of entity and column names; do not guess them. If it declares
   no entities yet, say so in your deliverable and name the file to fill in —
   an empty catalog is a finding, not a failure, and hunting the filesystem for
   data nobody catalogued is how a run ends up quoting an unrelated file.
2. Run `iof-pharma_comm-nbrx_trend {{metadata_dir}}/data/claims_q3.csv` and quote
   its JSON output. For each territory in `declining` give its NBRx change and
   its payer access tier from the extract. Name the territory the catalog says
   cannot be trended.
3. Create `{{output_dir}}/nbrx_dataset.csv`.

The CSV must contain these columns:

territory,nbrx_prior,nbrx_latest,nbrx_pct_change,trx_prior,trx_latest,trx_pct_change,declining

Populate the CSV using the output from
`iof-pharma_comm-nbrx_trend`.

Also write `{{output_dir}}/analyze.md` summarizing the results.
4. State gaps explicitly: "not available in `<entity>`". A gap is a finding.

## Output

Print at least one line of text immediately BEFORE every tool call. The
orchestrator's stream consumer requires every assistant turn to contain a text
block before any tool_use block; turns that open with a tool call are a known
cause of dropped responses.

Write `{{output_dir}}/OUTPUT.md` starting with exactly these two lines:

```
STATUS: done
OUTPUT: <one-line summary of analyze.md>
```
