
from app.data_loader import select_dataset, load_dataset
from app.data_inspector import inspect_data_quality
from app.data_cleaner import (
    generate_cleaning_plan,
    clean_dataset
)

# Load dataset
file_path = select_dataset()
df = load_dataset(file_path)

# Inspect data quality
quality_report = inspect_data_quality(df)

print("\n========== QUALITY REPORT ==========")
print(quality_report)

# Generate cleaning plan
cleaning_plan = generate_cleaning_plan(df, quality_report)

print("\n========== CLEANING PLAN ==========")
print(cleaning_plan)

# Apply cleaning plan
cleaned_df, cleaning_report = clean_dataset(df, cleaning_plan)

print("\n========== CLEANING REPORT ==========")
print(cleaning_report)

print("\nOriginal shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)
