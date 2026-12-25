
import json

from app.config import llm
from app.data_loader import load_dataset
from app.data_inspector import inspect_dataset, inspect_data_quality
from app.data_analyzer import (
    analyze_column,
    group_analysis,
    filter_dataset,
    detect_anomalies
)
from app.data_cleaner import (
    generate_cleaning_plan,
    clean_dataset,
    parse_llm_json
)
from app.visualizer import generate_visualization


# 1. Load dataset
def load_dataset_node(state):

    try:
        df = load_dataset(state["file_path"])

        return {
            "df": df,
            "error": None
        }

    except Exception as e:
        return {"error": str(e)}


# 2. Inspect data quality
def inspect_data_quality_node(state):

    try:
        quality_report = inspect_data_quality(state["df"])

        return {
            "quality_report": quality_report
        }

    except Exception as e:
        return {"error": str(e)}


# 3. Understand user's question
def understand_query_node(state):

    try:
        df = state["df"]

        dataset_context = {
            "columns": df.columns.tolist(),
            "data_types": df.dtypes.astype(str).to_dict(),
            "sample_records": df.head(3).to_dict(orient="records")
        }

        prompt = f"""
You are an AI data analysis assistant.

Dataset information:
{json.dumps(dataset_context, default=str)}

User question:
{state["question"]}

Choose exactly ONE operation from:

1. inspect
2. statistics
3. group
4. filter
5. anomaly
6. visualization
7. clean

Return ONLY valid JSON.

Use these structures:

For inspect:
{{
    "operation": "inspect"
}}

For statistics:
{{
    "operation": "statistics",
    "column": "column_name"
}}

For group:
{{
    "operation": "group",
    "group_column": "column_name",
    "value_column": "column_name",
    "aggregation": "sum"
}}

For filter:
{{
    "operation": "filter",
    "column": "column_name",
    "operator": ">",
    "value": 100
}}

For anomaly:
{{
    "operation": "anomaly",
    "column": "column_name"
}}

For visualization:
{{
    "operation": "visualization",
    "chart_type": "bar",
    "x_column": "column_name",
    "y_column": "column_name"
}}

For clean:
{{
    "operation": "clean"
}}

Rules:
- Use only existing dataset columns.
- Do not invent column names.
- Choose the operation that best matches the user's question.
- Return only JSON without markdown.
"""

        response = llm.invoke(prompt)

        plan = parse_llm_json(response.content)

        allowed_operations = [
            "inspect",
            "statistics",
            "group",
            "filter",
            "anomaly",
            "visualization",
            "clean"
        ]

        if plan.get("operation") not in allowed_operations:
            raise ValueError("Invalid operation returned by LLM.")

        return {"plan": plan}

    except Exception as e:
        return {"error": str(e)}


# 4. Generate cleaning plan
def generate_cleaning_plan_node(state):

    try:
        cleaning_plan = generate_cleaning_plan(
            state["df"],
            state["quality_report"]
        )

        return {
            "cleaning_plan": cleaning_plan
        }

    except Exception as e:
        return {"error": str(e)}


# 5. Ask for human approval
def human_approval_node(state):

    print("\n========== DATA QUALITY REPORT ==========")
    print(json.dumps(state["quality_report"], indent=4, default=str))

    print("\n========== PROPOSED CLEANING PLAN ==========")
    print(json.dumps(state["cleaning_plan"], indent=4))

    approval = input(
        "\nDo you approve this cleaning plan? (yes/no): "
    ).strip().lower()

    return {"approval": approval}


# 6. Execute cleaning
def execute_cleaning_node(state):

    try:
        cleaned_df, cleaning_report = clean_dataset(
            state["df"],
            state["cleaning_plan"]
        )

        return {
            "df": cleaned_df,
            "cleaning_report": cleaning_report,
            "analysis_result": {
                "original_shape": state["df"].shape,
                "cleaned_shape": cleaned_df.shape,
                "cleaning_report": cleaning_report
            }
        }

    except Exception as e:
        return {"error": str(e)}


# 7. Execute analysis
def execute_analysis_node(state):

    try:
        df = state["df"]
        plan = state["plan"]

        operation = plan["operation"]

        if operation == "inspect":
            result = inspect_dataset(df)

        elif operation == "statistics":
            result = analyze_column(
                df,
                plan["column"]
            )

        elif operation == "group":
            result = group_analysis(
                df,
                plan["group_column"],
                plan["value_column"],
                plan["aggregation"]
            )

        elif operation == "filter":
            result = filter_dataset(
                df,
                plan["column"],
                plan["operator"],
                plan["value"]
            )

        elif operation == "anomaly":
            result = detect_anomalies(
                df,
                plan["column"]
            )

        elif operation == "visualization":
            result = generate_visualization(
                df,
                plan["chart_type"],
                plan["x_column"],
                plan.get("y_column")
            )

        else:
            raise ValueError("Unsupported analysis operation.")

        return {"analysis_result": result}

    except Exception as e:
        return {"error": str(e)}


# 8. Generate final response
def generate_response_node(state):

    if state.get("error"):
        return {
            "final_answer": f"An error occurred: {state['error']}"
        }

    if (
        state.get("plan", {}).get("operation") == "clean"
        and state.get("approval") != "yes"
    ):
        return {
            "final_answer": "Cleaning was not approved. The original dataset remains unchanged."
        }

    result = state.get("analysis_result")

    prompt = f"""
You are an AI data analysis assistant.

User question:
{state["question"]}

Analysis result:
{json.dumps(result, indent=4, default=str)}

Explain the result clearly and accurately.
Do not invent statistics or information.
"""

    try:
        response = llm.invoke(prompt)

        return {
            "final_answer": response.content
        }

    except Exception as e:
        return {
            "error": str(e),
            "final_answer": f"Could not generate the final response: {str(e)}"
        }
