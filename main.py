
from app.graph import graph
from app.data_loader import select_dataset


def ask_agent():

    print("\n===================================")
    print("       AI DATA ANALYSIS AGENT")
    print("===================================")

    # Select dataset
    try:
        file_path = select_dataset()
        print(f"\nDataset selected: {file_path}")

    except Exception as e:
        print(f"\nDataset selection failed: {e}")
        return

    # Ask questions continuously
    while True:

        question = input(
            "\nAsk a question about your dataset (or type 'exit'): "
        ).strip()

        if question.lower() == "exit":
            print("\nAgent stopped.")
            break

        if not question:
            print("Please enter a question.")
            continue

        # Initialize graph state
        initial_state = {
            "messages": [],
            "file_path": file_path,
            "df": None,
            "question": question,
            "plan": {},
            "analysis_result": None,
            "final_answer": "",
            "error": None,
            "quality_report": {},
            "cleaning_plan": {},
            "cleaning_report": [],
            "approval": ""
        }

        # Execute LangGraph
        try:
            result = graph.invoke(initial_state)

            print("\n========== AGENT RESPONSE ==========")
            print(result.get("final_answer", "No response generated."))

        except Exception as e:
            print(f"\nWorkflow failed: {e}")


if __name__ == "__main__":
    ask_agent()
