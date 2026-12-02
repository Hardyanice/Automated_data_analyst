from models.llm import chat_json
from models.schemas import EVIDENCE_SCHEMA

from analysis.dataframe import load_dataframe
from graph.state import AnalystState
from visualization.chart_generator import create_chart


EVIDENCE_SYSTEM_PROMPT = """
You are the Evidence and Visualization Agent in an
evidence-driven AI data analyst system.

Your job is to determine what visual evidence is needed to
support the analytical insights produced by the system.

For each insight:

1. Identify the type of evidence needed.
2. Select an appropriate chart type.
3. Select the relevant dataset columns.
4. Select an appropriate aggregation when required.

Available chart types:

- bar: categorical comparisons
- line: trends over an ordered/time dimension
- scatter: relationships between two numeric variables
- histogram: distribution of a numeric variable

Available aggregations:

- none
- sum
- mean
- median
- count

Rules:

- Use only columns that exist in the dataset metadata.
- Do not invent columns.
- Choose a chart that directly supports the insight.
- Do not use a chart merely because one is possible.
- Do not calculate values yourself.
- The actual chart will be generated deterministically from
  the dataset.
- Histogram uses only x_column.
- For histogram, y_column must be "none" and aggregation must be "none".
- Scatter represents relationships between two numeric variables and should use aggregation "none".
- For count aggregation, y_column should be "none".
- For sum, mean, or median, y_column must be a relevant numeric column.
- Return only the requested JSON structure.
"""


def evidence_agent_node(state: AnalystState) -> dict:
    """Generate visual evidence for synthesized insights."""

    user_query = state["user_query"]
    insights = state["insights"]
    dataframe_metadata = state["dataframe_metadata"]

    user_message = f"""
User question:
{user_query}

Insights:
{insights}

Dataset metadata:
{dataframe_metadata}

Determine the visual evidence required to support these insights.
"""

    plan = chat_json(
        messages=[
            {
                "role": "system",
                "content": EVIDENCE_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=EVIDENCE_SCHEMA,
    )

    df = load_dataframe(state["dataset_path"])

    evidence_items = []
    charts = []

    for item in plan["evidence_items"]:
        insight_index = item["insight_index"]

        chart = create_chart(
            df=df,
            chart_type=item["chart_type"],
            x_column=item["x_column"],
            y_column=item["y_column"],
            aggregation=item["aggregation"],
        )

        chart_id = f"chart_{len(charts) + 1}"

        charts.append(
            {
                "chart_id": chart_id,
                "insight_index": insight_index,
                "chart": chart,
            }
        )

        evidence_items.append(
            {
                "insight_index": insight_index,
                "chart_id": chart_id,
                "evidence_type": item["evidence_type"],
                "chart_type": item["chart_type"],
                "x_column": item["x_column"],
                "y_column": item["y_column"],
                "aggregation": item["aggregation"],                
            }
        )

    return {
        "evidence": evidence_items,
        "charts": charts,
    }