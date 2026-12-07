## Ticket
Closes #

## What
<!-- What changed, in bullet points -->

## Why
<!-- Business reason / ticket context -->

## Testing
<!-- Dev run evidence: dates loaded, row counts, DQ results, reconciliation vs .ctl -->
| load_date | source count | loaded count | match |
|---|---|---|---|

## Checklist
- [ ] No hardcoded catalog, uses `catalog` widget
- [ ] Re-run of the same date does not create duplicates
- [ ] No `display()` left in pipeline notebooks
- [ ] Job YAML updated if a new notebook/task was added
- [ ] Docs updated (architecture table inventory, data dictionary)
