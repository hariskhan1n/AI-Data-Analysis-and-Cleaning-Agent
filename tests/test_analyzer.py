
from app.data_loader import select_dataset, load_dataset
from app.data_analyzer import (
    analyze_column,
    group_analysis,
    filter_dataset,
    detect_anomalies
)

file_path = select_dataset()
df = load_dataset(file_path)

print("\n========== COLUMN ANALYSIS ==========")
print(analyze_column(df, "id"))

print("\n========== GROUP ANALYSIS ==========")
print(group_analysis(df, "country", "id", "count"))

print("\n========== FILTER DATASET ==========")
print(filter_dataset(df, "id", ">", 990))

print("\n========== ANOMALY DETECTION ==========")
print(detect_anomalies(df, "id"))
