# Databricks notebook source
# MAGIC %md
# MAGIC # Setup: catalog, schemas and landing volume
# MAGIC In dev and prod the platform team runs this once. Safe to re-run (IF NOT EXISTS).

# COMMAND ----------

dbutils.widgets.text("catalog", "healthindia")
catalog = dbutils.widgets.get("catalog")

# COMMAND ----------

spark.sql(f"CREATE CATALOG IF NOT EXISTS {catalog} COMMENT 'HealthIndia TPA claims'")

for schema, comment in [
    ("landing", "Raw files delivered by upstream (ADF / SFTP)"),
    ("bronze", "Source data as received, Delta"),
    ("silver", "Cleaned, validated, conformed"),
    ("gold", "Reporting tables"),
    ("audit", "Load audit and reconciliation"),
]:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema} COMMENT '{comment}'")

spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.landing.raw_files COMMENT 'Landing zone for source files'")

display(spark.sql(f"SHOW SCHEMAS IN {catalog}"))
