from typing import Annotated, Any, TypedDict

def merge_analysis_results(
    current: dict[str, Any],
    update: dict[str, Any],
) -> dict[str, Any]:
    """Merge analysis results from multiple analysis agents."""

    return {
        **current,
        **update,
    }

class AnalystState(TypedDict, total=False):
    # User input
    user_query: str
    dataset_path: str

    # Dataset information
    dataframe_metadata: dict[str, Any]

    # Planning
    analysis_plan: list[dict[str, Any]]
    selected_agents: list[str]

    # Analysis
    analysis_results: Annotated[
        dict[str, Any],
        merge_analysis_results,
    ]


    # Insights
    insights: list[dict[str, Any]]

    # Evidence and visualization
    evidence: list[dict[str, Any]]
    charts: list[dict[str, Any]]

    # Validation
    critic_results: list[dict[str, Any]]
    validation_results: dict[str, Any]

    # Final output
    final_report: str

    # Error handling
    errors: list[str]