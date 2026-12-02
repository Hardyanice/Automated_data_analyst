from models.llm import chat_json
from models.schemas import PANDAS_ANALYSIS_SCHEMA

from analysis.dataframe import (
    group_and_aggregate,
    load_dataframe,
    sort_dataframe,
)
from graph.state import AnalystState


PANDAS_SYSTEM_PROMPT = """
You are the Pandas analysis agent in an AI data analyst system.

Your job is to translate the assigned analytical task into
structured Pandas operations.

You do NOT calculate the result yourself.

The actual calculations will be performed deterministically
using Pandas.

Available operation:

group_aggregate
- Groups a dataset by a categorical column.
- Aggregates a numeric column.
- Supported aggregations:
  sum, mean, median, min, max, count.

Rules:

- Only use columns that exist in the supplied dataset metadata.
- Do not invent column names.
- Prefer straightforward dataframe operations.
- Return only the requested JSON structure.
"""


def pandas_agent_node(state: AnalystState) -> dict:
    """Perform the Pandas analysis specified by the analysis plan."""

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

Translate the required Pandas analysis into structured operations.
"""

    plan = chat_json(
        messages=[
            {
                "role": "system",
                "content": PANDAS_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=PANDAS_ANALYSIS_SCHEMA,
    )

    df = load_dataframe(dataset_path)

    results = []

    for operation in plan["operations"]:
        if operation["operation"] == "group_aggregate":
            result_df = group_and_aggregate(
                df=df,
                group_by=operation["group_by"],
                aggregation_column=operation["aggregation_column"],
                aggregation=operation["aggregation"],
            )

            result_df = sort_dataframe(
                result_df,
                result_df.columns[-1],
                descending=True,
            )

            results.append(
                {
                    "operation": operation,
                    "result": result_df.to_dict(
                        orient="records"
                    ),
                }
            )

    return {
        "analysis_results": {
            "pandas": results,
        }
    }