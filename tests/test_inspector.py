
from app.data_loader import select_dataset, load_dataset
from app.data_inspector import inspect_dataset, inspect_data_quality

file_path = select_dataset()
df = load_dataset(file_path)

print("\n========== DATASET INSPECTION ==========")
print(inspect_dataset(df))

print("\n========== DATA QUALITY REPORT ==========")
print(inspect_data_quality(df))
