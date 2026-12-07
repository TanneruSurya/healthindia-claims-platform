# Contributing

## Workflow
1. One ticket = one branch. Branch from the latest `main`:
   `feature/HICP-<number>-<short-name>`, `fix/HICP-<number>-<short-name>`
2. Commit small and often. Message format: `HICP-<number>: <what changed>`
3. Test in **dev** with real dev data. Put counts and checks in the PR description.
4. Open a PR to `main` using the template. Link the ticket with `Closes #<issue>`.
5. Address every review comment, push to the same branch, reply on the PR.
6. After approval: merge, delete the branch, move the ticket to Done.

Never commit directly to `main`.

## Coding standards
| Rule | Why |
|---|---|
| No hardcoded catalog. Use the `catalog` widget. | Same code runs in dev and prod |
| Parameterise by `load_date` for daily loads | Any date can be reprocessed |
| Writes must be idempotent (`replaceWhere` / `MERGE`) | Re-runs never create duplicates |
| Bronze keeps data as received, all STRING, plus audit columns from `src/common/audit.py` | Traceability back to the source file |
| Types, cleaning and DQ happen in Silver. Failed rows go to quarantine with a reason. | Bad data never reaches reports |
| No `display()` in pipeline notebooks. Print counts instead. | Jobs don't need it; it re-reads data |
| Reusable logic goes in `src/common/` with a unit test | Tested once, used everywhere |
| No credentials in code. Use secret scopes. | Security |
| No data files in the repo | PII and size |

## Naming
| Object | Pattern | Example |
|---|---|---|
| Bronze table | `bronze.<source>_raw` | `bronze.claims_raw` |
| Silver table | `silver.<entity>` | `silver.claims` |
| Quarantine | `silver.<entity>_quarantine` | `silver.claims_quarantine` |
| Gold table | `gold.<report>` | `gold.claims_tat` |
| Notebook | `<layer>_<entity>.py` | `bronze_claims.py` |
