from models.llm import chat_json
from models.schemas import ROUTER_SCHEMA

from graph.state import AnalystState


ROUTER_SYSTEM_PROMPT = """
You are the analysis routing agent for an AI data analyst system.

Your job is to examine:
1. The user's analytical question.
2. The analysis plan created by the planner.
3. The actual dataset metadata created by the profiler.

Based on this information, determine which analysis agents should execute.

Available analysis agents:

- pandas:
  Filtering, grouping, aggregation, sorting, transformations,
  descriptive analysis, and general dataframe operations.

- statistics:
  Correlations, statistical tests, distributions, regression,
  significance testing, and statistical inference.

Visualization is NOT an analysis routing option.
Visual evidence is handled separately by the Evidence Agent
after analytical insights have been generated.

Rules:

- Only select agents that are actually useful for answering the question.
- Do not select an agent merely because it is available.
- Use the dataset metadata to determine whether an agent is appropriate.
- Do not invent columns.
- Prefer pandas for straightforward dataframe analysis.
- Use statistics when statistical reasoning or statistical tests are required.
- Multiple analysis agents may be selected when genuinely necessary.
- Do not select visualization.
- Return only the requested JSON structure.
"""


def router_node(state: AnalystState) -> dict:
    """Select the analysis agents required for the current question."""

    user_query = state["user_query"]
    analysis_plan = state["analysis_plan"]
    dataframe_metadata = state["dataframe_metadata"]

    user_message = f"""
User question:
{user_query}

Analysis plan:
{analysis_plan}

Dataset metadata:
{dataframe_metadata}

Determine which available analysis agents should execute.
Do not select visualization; visualization is handled later by the Evidence Agent.
"""

    result = chat_json(
        messages=[
            {
                "role": "system",
                "content": ROUTER_SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        schema=ROUTER_SCHEMA,
    )

    return {
        "selected_agents": result["selected_agents"],
    }