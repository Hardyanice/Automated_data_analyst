from graph.state import AnalystState

def route_analysis(state: AnalystState) -> list[str]:
    """
    Determine which agent will be used:
    -pandas
    -statsitics
    -both
    """
    selected_agents = state.get("selected_agents", [])

    destinations = []

    if "pandas" in selected_agents:
        destinations.append("pandas")

    if "statistics" in selected_agents:
        destinations.append("statistics")

    if not destinations:
        raise ValueError(
            "Router selected no analysis agents."
            )

    return destinations