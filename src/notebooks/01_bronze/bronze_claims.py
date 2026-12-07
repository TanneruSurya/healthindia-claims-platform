# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze: claims
# MAGIC Loads one day of claims JSON from the landing volume into `<catalog>.bronze.claims_raw`, as received.
# MAGIC Re-running a `load_date` replaces that date only (no duplicates).

# COMMAND ----------

import os
import sys

# Make src/ importable whether this runs from a Git folder or a deployed bundle
repo_root = os.path.abspath(os.path.join(os.getcwd(), "..", "..", ".."))
if repo_root not in sys.path:
    sys.path.append(repo_root)

from src.common.audit import add_audit_columns

# COMMAND ----------

dbutils.widgets.text("catalog", "healthindia")
dbutils.widgets.text("load_date", "2024-07-15")

catalog   = dbutils.widgets.get("catalog")
load_date = dbutils.widgets.get("load_date")

source_path  = f"/Volumes/{catalog}/landing/raw_files/claims/{load_date}/claims_*.json"
target_table = f"{catalog}.bronze.claims_raw"

print(catalog, load_date, source_path, target_table)

# COMMAND ----------

# All values as STRING: source sends amounts as both number and string. Types are fixed in Silver.
claims_schema = """
    claim_id STRING, admission_id STRING, policy_id STRING, member_id STRING, hospital_id STRING,
    claim_type STRING, intimation_date STRING, admission_date STRING, discharge_date STRING,
    diagnosis_code STRING, claim_status STRING,
    billing STRUCT<
        claimed_amount: STRING, approved_amount: STRING, settled_amount: STRING,
        deductions: ARRAY<STRUCT<type: STRING, amount: STRING>>
    >,
    settlement_date STRING, rejection_reason STRING, last_updated_ts STRING
"""

# COMMAND ----------

df = spark.read.schema(claims_schema).json(source_path)

row_count = df.count()
print(f"Rows read for {load_date}: {row_count}")

# COMMAND ----------

(add_audit_columns(df, load_date)
    .write
    .format("delta")
    .mode("overwrite")
    .option("replaceWhere", f"_load_date = '{load_date}'")
    .saveAsTable(target_table))

print("Loaded", load_date, "into", target_table)
