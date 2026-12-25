
import pandas as pd
import numpy as np


def inspect_dataset(df):

    numeric_columns = df.select_dtypes(
        include=[np.number]
    ).columns

    numeric_summary = (
        df[numeric_columns].describe().to_dict()
        if len(numeric_columns) > 0
        else {}
    )

    return {
        "shape": df.shape,
        "columns": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "sample_records": df.head(5).to_dict(
            orient="records"
        ),
        "numeric_summary": numeric_summary
    }


def inspect_data_quality(df):

    report = {
        "missing_values": {
            k: int(v)
            for k, v in df.isnull().sum().items()
        },
        "duplicate_rows": int(df.duplicated().sum()),
        "data_types": df.dtypes.astype(str).to_dict(),
        "unique_values": {}
    }

    for column in df.select_dtypes(
        include=["object", "string"]
    ).columns:

        report["unique_values"][column] = (
            df[column].dropna().unique().tolist()[:20]
        )

    return report
