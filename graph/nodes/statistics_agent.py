from models.llm import chat_json
from models.schemas import STATISTICS_ANALYSIS_SCHEMA

from analysis.dataframe import load_dataframe
from analysis.statistics import calculate_correlation
from graph.state import AnalystState


STATISTICS_SYSTEM_PROMPT = """
You are the Statistics analysis agent in an AI data analyst system.

Your job is to translate the assigned analytical task into
structured statistical operations.

You do NOT calculate the statistical result yourself.

The actual calculations will be performed deterministically
using Python and Pandas.

Available operation:

correlation
- Measures the relationship between two numeric columns.
- Supported methods:
  pearson, spearman.

Rules:

- Only use columns that exist in the supplied dataset metadata.
- Only use numeric columns for correlation.
- Do not invent column names.
- Select statistics only when they are relevant to the user's question.
- Return only the requested JSON structure.
"""


def statistics_agent_node(state: AnalystState) -> dict:
    """Perform statistical analysis specified by the analysis plan."""

    dataset_path = state["dataset_path"]
    analysis_plan = state["analysis_plan"]
    dataframe_metadata = state["dataframe_metadata"]
    user_query = state["user_query"]

    user_message = f"""
User question:
{user_query}

Assigned analysis plan:
{analysis_plan}

Dataset metadata:
{dataframe_metadata}

Translate the required statistical analysis into
structured operations.
"""

    plan = chat_json(
        messages=[
            {
                "role": "system",
                "content": STATISTICS_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=STATISTICS_ANALYSIS_SCHEMA,
    )

    df = load_dataframe(dataset_path)

    results = []

    for operation in plan["operations"]:
        if operation["operation"] == "correlation":
            result = calculate_correlation(
                df=df,
                column_x=operation["column_x"],
                column_y=operation["column_y"],
                method=operation["method"],
            )

            results.append(
                {
                    "operation": operation,
                    "result": result,
                }
            )

    return {
        "analysis_results": {
            "statistics": results,
        }
    }