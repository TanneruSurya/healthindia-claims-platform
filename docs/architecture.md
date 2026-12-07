# Architecture

## Sources
| Source | Owner | Format | Frequency | Landing path (`/Volumes/<catalog>/landing/raw_files/...`) |
|---|---|---|---|---|
| Member feed, STAR | Insurer | CSV (`,`) | Daily | `insurer_feeds/<date>/STAR_members_<yyyymmdd>.csv` |
| Member feed, ICICI | Insurer | TXT (`\|`) | Daily | `insurer_feeds/<date>/ICICI_members_<yyyymmdd>.txt` |
| Network hospitals | Provider network team | CSV | Weekly | `hospital_sftp/network_hospitals/` |
| Admissions | Hospitals (SFTP) | CSV | Daily | `hospital_sftp/admissions/<date>/` |
| Claims | Claims system export | JSON Lines + `.ctl` | Daily | `claims/<date>/claims_<yyyymmdd>.json` |
| Reference: ICD-10, claim status | Internal | CSV | Ad hoc | `reference/` |

Every claims file comes with a `.ctl` control file (`record_count`, `total_claimed_amount`) used for reconciliation.

## Known source behaviour
- The same `claim_id` is sent again on later days when its status changes. `last_updated_ts` decides the latest version.
- Insurers add columns without notice. Bronze must not fail on new columns.
- Files can arrive late. Any `load_date` must be reloadable without duplicates.
- Resent records produce exact duplicates.

## Table inventory
| Table | Layer | Status | Ticket |
|---|---|---|---|
| `bronze.claims_raw` | Bronze | ✅ Live | HICP-101 |
| `bronze.members_raw` | Bronze | Planned | |
| `bronze.admissions_raw`, `bronze.hospitals_raw`, reference | Bronze | Planned | |
| `silver.claims`, `silver.claims_quarantine` | Silver | Planned | |
| `gold.claims_status_summary`, `gold.claims_tat`, `gold.settlement_report` | Gold | Planned | |
| `audit.load_reconciliation` | Audit | Planned | |

## Security
- PII: `member_name`, `patient_name`, `phone`, `policy_id`. Masked for everyone except the `claims_admin` group.
- Analysts read **gold** only. Engineers have full access in dev, read only in prod.
