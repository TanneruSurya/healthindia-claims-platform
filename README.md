# HealthIndia Claims Data Platform

Data pipelines for **HealthIndia Insurance TPA**. We bring policyholder, network hospital and claims data from insurers and internal systems into one reporting layer for claims tracking, TAT and settlement reporting.

**Platform:** Databricks (Unity Catalog, Delta Lake, PySpark, Workflows), deployed with Databricks Asset Bundles.
**Team:** Data Engineering, Claims Analytics.

---

## 1. Architecture

```
Insurers / Hospitals / Claims system
        │  SFTP, API exports          (owned by upstream: ADF)
        ▼
<catalog>.landing.raw_files            UC Volume, date folders: <source>/<yyyy-mm-dd>/
        │  src/notebooks/01_bronze     as received + audit columns
        ▼
<catalog>.bronze.*
        │  src/notebooks/02_silver     clean, validate, dedup, latest state; bad rows → quarantine
        ▼
<catalog>.silver.*
        │  src/notebooks/03_gold       reporting models
        ▼
<catalog>.gold.*   →  Claims status, TAT, settlement dashboards
```

Details, source list and table inventory: [docs/architecture.md](docs/architecture.md).
Column definitions: [docs/data_dictionary.md](docs/data_dictionary.md).

> **Data is never stored in this repository.** Source files land in the landing volume through the upstream ingestion. This repo holds code, job definitions, tests and docs only.

## 2. Environments

| Target | Catalog | Who deploys | Access for developers |
|---|---|---|---|
| `dev` | `healthindia` | You, from your branch | Full |
| `prod` | `healthindia_prod` | CD pipeline after merge to `main` | Read only on gold |

Notebooks never hardcode a catalog. Every notebook takes a `catalog` widget; jobs pass it from the bundle variable.

## 3. Repository layout

```
├── databricks.yml              Bundle config: variables and targets (dev / prod)
├── resources/                  Job definitions (YAML)
│   └── claims_daily.job.yml
├── src/
│   ├── common/                 Shared Python code (audit columns, DQ helpers). Unit tested.
│   └── notebooks/
│       ├── 00_setup/           Catalog, schemas, volumes (platform team, run once)
│       ├── 01_bronze/          One notebook per source
│       ├── 02_silver/
│       └── 03_gold/
├── tests/                      pytest unit tests for src/common
├── docs/                       Architecture, data dictionary
└── .github/                    CI workflow, PR template, CODEOWNERS
```

## 4. Getting started (day 1)

1. Read this README, [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/architecture.md](docs/architecture.md).
2. In Databricks: **Workspace → Create → Git folder** → this repo's URL. Work only inside this Git folder.
3. Check your access: you should be able to run `SHOW SCHEMAS IN healthindia`. If not, raise an access request.
4. Pick up your assigned ticket from **Issues**.

## 5. Running

**Single notebook (development):** open it in your Git folder, set the widgets (`catalog`, `load_date`), Run all.

**Full job in dev (bundle):**
```bash
databricks bundle validate
databricks bundle deploy -t dev
databricks bundle run claims_daily -t dev --params load_date=2024-07-15
```

**Unit tests (local):**
```bash
pip install -r requirements-dev.txt
pytest -q
```

## 6. Ownership and support
- Code owners: see `.github/CODEOWNERS`. Every PR needs one approval.
- Job failures alert the on-call engineer (see ticket for alert setup).
