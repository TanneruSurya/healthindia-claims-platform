from pyspark.sql import functions as F

from src.common.audit import add_audit_columns


def test_add_audit_columns(spark):
    df = spark.createDataFrame([("CLM1",), ("CLM2",)], ["claim_id"])

    out = add_audit_columns(df, "2024-07-15", source_file=F.lit("claims_20240715.json"))

    assert out.columns == ["claim_id", "_source_file", "_ingest_ts", "_load_date"]
    rows = out.collect()
    assert len(rows) == 2
    assert str(rows[0]["_load_date"]) == "2024-07-15"
    assert rows[0]["_source_file"] == "claims_20240715.json"
