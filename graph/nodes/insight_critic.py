from models.llm import chat_json
from models.schemas import CRITIC_SCHEMA

from graph.state import AnalystState


CRITIC_SYSTEM_PROMPT = """
You are the Insight Critic in an evidence-driven AI data
analyst system.

Your job is to critically evaluate analytical insights
produced by the Insight Synthesizer.

For each insight:

For each insight:

1. Check whether the deterministic analysis results support
   the claim.
2. Check whether important numerical values in the claim
   match the analysis results.
3. Check whether the claim is consistent with the analysis
   source.
4. Check whether the generated evidence supports the claim.
5. Check whether the chart type is appropriate for the claim.
6. Check whether the chart uses relevant dataset columns.
7. Check whether the evidence data is consistent with the
   deterministic analysis results.
8. Identify unsupported or exaggerated conclusions.
9. Check for causal language that is not justified by the
   analysis.
10. Determine whether the insight is supported, questionable,
    or unsupported.

Evidence verification rules:

- Treat deterministic analysis results as the primary source
  of truth.
- Treat generated chart data as evidence derived from the
  dataset, not as an independent source of truth.
- The evidence must directly relate to the insight.
- A visually plausible chart is not sufficient evidence.
- Do not assume that a chart supports a claim merely because
  it contains the relevant columns.
- Do not perform new calculations.
- Do not invent values.

Important rules:

- Do not perform new calculations.
- Do not invent data.
- Do not invent columns or values.
- Treat deterministic analysis results as the source of truth.
- Correlation does not establish causation.
- A claim must not be considered supported merely because it
  sounds plausible.
- Evaluate every insight independently.
- Return only the requested JSON structure.
"""


def insight_critic_node(state: AnalystState) -> dict:
    """Critically evaluate synthesized analytical insights."""

    user_query = state["user_query"]
    insights = state["insights"]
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

Evaluate each analytical insight against the deterministic
analysis results and available evidence.
"""

    result = chat_json(
        messages=[
            {
                "role": "system",
                "content": CRITIC_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=CRITIC_SCHEMA,
    )

    return {
        "critic_results": result["critic_results"],
    }