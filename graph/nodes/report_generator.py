from models.llm import chat_json
from models.schemas import REPORT_SCHEMA

from graph.state import AnalystState


REPORT_SYSTEM_PROMPT = """
You are the Report Generator in an evidence-driven
AI data analyst system.

Your job is to produce the final answer to the user's
analytical question using only the verified information
provided by the system.

The report should:

1. Directly answer the user's question.
2. Present only insights that are supported by the
   deterministic analysis and evidence.
3. Use important numerical values when available.
4. Clearly distinguish factual findings from interpretation.
5. Avoid unsupported claims.
6. Do not introduce calculations that were not provided.
7. Do not invent data, values, or columns.
8. Do not claim causation from correlation.
9. Keep the response concise but informative.
10. If an insight is questionable or unsupported, do not
    present it as an established fact.

The final response should be suitable for displaying directly
to the user.

Return only the requested JSON structure.
"""


def report_generator_node(state: AnalystState) -> dict:
    """Generate the final user-facing analytical report."""

    user_query = state["user_query"]
    insights = state.get("insights", [])
    analysis_results = state.get(
        "analysis_results",
        {},
    )
    evidence = state.get(
        "evidence",
        [],
    )
    charts = state.get(
        "charts",
        [],
    )
    critic_results = state.get(
        "critic_results",
        [],
    )

    user_message = f"""
User question:
{user_query}

Analytical insights:
{insights}

Deterministic analysis results:
{analysis_results}

Evidence:
{evidence}

Charts:
{charts}

Critic results:
{critic_results}

Generate the final analytical report.
Only present conclusions that are supported by the
available analysis and evidence.
"""

    result = chat_json(
        messages=[
            {
                "role": "system",
                "content": REPORT_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=REPORT_SCHEMA,
    )

    return {
        "final_report": result["report"],
    }