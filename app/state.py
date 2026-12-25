
from typing import TypedDict, Any, Optional


class AgentState(TypedDict):

    messages: list

    file_path: str
    df: Any

    question: str
    plan: dict

    analysis_result: Any
    final_answer: str

    error: Optional[str]

    quality_report: dict
    cleaning_plan: dict
    cleaning_report: list

    approval: str
