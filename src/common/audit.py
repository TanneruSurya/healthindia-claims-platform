"""Audit columns added to every Bronze table."""
from pyspark.sql import Column, DataFrame
from pyspark.sql import functions as F


def add_audit_columns(df: DataFrame, load_date: str, source_file: Column | None = None) -> DataFrame:
    """Add _source_file, _ingest_ts and _load_date.

    source_file defaults to the file path from the reader's _metadata column,
    which exists only for file-based reads. Pass a column explicitly otherwise.
    """
    if source_file is None:
        source_file = F.col("_metadata.file_path")
    return (
        df.withColumn("_source_file", source_file)
          .withColumn("_ingest_ts", F.current_timestamp())
          .withColumn("_load_date", F.lit(load_date).cast("date"))
    )
