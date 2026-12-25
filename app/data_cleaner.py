
import json
import re
import pandas as pd

from app.config import llm


# 1. Parse LLM JSON response
def parse_llm_json(content):

    content = content.strip()

    content = re.sub(r"^```json\s*", "", content)
    content = re.sub(r"^```\s*", "", content)
    content = re.sub(r"\s*```$", "", content)

    return json.loads(content)


# 2. Generate cleaning plan using LLM
def generate_cleaning_plan(df, quality_report):

    dataset_context = {
        "columns": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "quality_report": quality_report
    }

    prompt = f"""
You are a data cleaning assistant.

Analyze this dataset information:

{json.dumps(dataset_context, default=str)}

Create a data cleaning plan.

Return ONLY valid JSON using this structure:

{{
    "missing_values": {{
        "column_name": "mean"
    }},
    "remove_duplicates": true,
    "standardize_text": true
}}

Rules:
- For missing_values, use only: drop, mean, median, mode.
- Use mean or median only for numeric columns.
- Use mode for categorical columns.
- Only include columns that actually contain missing values.
- Do not invent column names.
- remove_duplicates must be true or false.
- standardize_text must be true or false.
"""

    response = llm.invoke(prompt)

    return parse_llm_json(response.content)


# 3. Execute cleaning plan
def clean_dataset(df, cleaning_plan):

    cleaned_df = df.copy()
    cleaning_report = []

    # Handle missing values
    missing_values = cleaning_plan.get("missing_values", {})

    for column, strategy in missing_values.items():

        if column not in cleaned_df.columns:
            continue

        if strategy == "drop":
            cleaned_df = cleaned_df.dropna(subset=[column])
            cleaning_report.append(
                f"Dropped rows with missing values in {column}"
            )

        elif strategy == "mean":
            if pd.api.types.is_numeric_dtype(cleaned_df[column]):
                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].mean()
                )
                cleaning_report.append(
                    f"Filled missing values in {column} with mean"
                )

        elif strategy == "median":
            if pd.api.types.is_numeric_dtype(cleaned_df[column]):
                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].median()
                )
                cleaning_report.append(
                    f"Filled missing values in {column} with median"
                )

        elif strategy == "mode":
            modes = cleaned_df[column].mode()

            if not modes.empty:
                cleaned_df[column] = cleaned_df[column].fillna(
                    modes.iloc[0]
                )
                cleaning_report.append(
                    f"Filled missing values in {column} with mode"
                )

    # Remove duplicate rows
    if cleaning_plan.get("remove_duplicates", False):

        before = len(cleaned_df)

        cleaned_df = cleaned_df.drop_duplicates()

        removed = before - len(cleaned_df)

        cleaning_report.append(
            f"Removed {removed} duplicate rows"
        )

    # Standardize text
    if cleaning_plan.get("standardize_text", False):

        text_columns = cleaned_df.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:

            cleaned_df[column] = cleaned_df[column].apply(
                lambda value: value.strip().title()
                if isinstance(value, str)
                else value
            )

        cleaning_report.append("Standardized text columns")

    return cleaned_df, cleaning_report
