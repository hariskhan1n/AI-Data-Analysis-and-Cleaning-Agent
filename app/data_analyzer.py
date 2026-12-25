
import pandas as pd


# 1. Analyze a single column
def analyze_column(df, column):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must be numeric.")

    return {
        "column": column,
        "count": int(df[column].count()),
        "sum": float(df[column].sum()),
        "mean": float(df[column].mean()),
        "median": float(df[column].median()),
        "min": float(df[column].min()),
        "max": float(df[column].max()),
        "std": float(df[column].std())
    }


# 2. Group analysis
def group_analysis(df, group_column, value_column, aggregation):

    if group_column not in df.columns:
        raise ValueError(f"Column '{group_column}' does not exist.")

    if value_column not in df.columns:
        raise ValueError(f"Column '{value_column}' does not exist.")

    allowed_aggregations = ["sum", "mean", "count", "min", "max"]

    if aggregation not in allowed_aggregations:
        raise ValueError("Unsupported aggregation method.")

    if aggregation != "count":
        if not pd.api.types.is_numeric_dtype(df[value_column]):
            raise ValueError("Value column must be numeric.")

    result = df.groupby(group_column)[value_column].agg(aggregation)

    return result.to_dict()


# 3. Filter dataset
def filter_dataset(df, column, operator, value):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    operations = {
        "==": lambda s, v: s == v,
        "!=": lambda s, v: s != v,
        ">": lambda s, v: s > v,
        "<": lambda s, v: s < v,
        ">=": lambda s, v: s >= v,
        "<=": lambda s, v: s <= v
    }

    if operator not in operations:
        raise ValueError("Unsupported filter operator.")

    series = df[column]

    if pd.api.types.is_numeric_dtype(series):
        value = float(value)

    elif pd.api.types.is_datetime64_any_dtype(series):
        value = pd.to_datetime(value)

    result = df[operations[operator](series, value)]

    return {
        "matching_records": len(result),
        "records": result.to_dict(orient="records")
    }


# 4. Detect anomalies using IQR
def detect_anomalies(df, column):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must be numeric.")

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    anomalies = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    return {
        "column": column,
        "lower_bound": float(lower_bound),
        "upper_bound": float(upper_bound),
        "anomaly_count": len(anomalies),
        "anomalies": anomalies.to_dict(orient="records")
    }
