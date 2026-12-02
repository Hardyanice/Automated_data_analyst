from models.llm import chat_json
from models.schemas import INSIGHT_SYNTHESIS_SCHEMA

from graph.state import AnalystState


INSIGHT_SYSTEM_PROMPT = """
You are the Insight Synthesizer in an evidence-driven AI data
analysis system.

Your job is to convert deterministic analysis results into
clear, factual analytical claims.

You receive:
- The user's original question.
- The analysis plan.
- Results produced by deterministic analysis agents.

Your responsibilities:

1. Identify the important findings in the analysis results.
2. Convert those findings into explicit analytical claims.
3. Include the numerical or categorical evidence supporting
   each claim.
4. Identify which analysis agent produced the supporting result.
5. Assign a confidence level based only on the available evidence.

Rules:

- Do NOT perform new calculations.
- Do NOT invent values.
- Do NOT invent dataset columns.
- Do NOT make claims that are unsupported by the analysis results.
- Preserve important numerical values from the analysis results.
- Distinguish correlation from causation.
- A correlation must never be described as proof that one variable
  causes another.
- If the available analysis is insufficient to answer part of the
  question, do not fabricate an answer.
- Keep claims concise and analytically precise.
- Return only the requested JSON structure.
"""


def insight_synthesizer_node(state: AnalystState) -> dict:
    """Convert analysis results into explicit analytical insights."""

    user_query = state["user_query"]
    analysis_plan = state["analysis_plan"]
    analysis_results = state.get("analysis_results", {})

    user_message = f"""
User question:
{user_query}

Analysis plan:
{analysis_plan}

Deterministic analysis results:
{analysis_results}

Synthesize the important findings into explicit analytical claims.
"""

    result = chat_json(
        messages=[
            {
                "role": "system",
                "content": INSIGHT_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=INSIGHT_SYNTHESIS_SCHEMA,
    )

    return {
        "insights": result["insights"],
    }