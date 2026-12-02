from graph.edges.routing import route_analysis
from graph.state import merge_analysis_results


def test_route_to_pandas():
    state = {
        "selected_agents": ["pandas"],
    }

    result = route_analysis(state)

    assert result == ["pandas"]


def test_route_to_statistics():
    state = {
        "selected_agents": ["statistics"],
    }

    result = route_analysis(state)

    assert result == ["statistics"]


def test_route_to_both_agents():
    state = {
        "selected_agents": [
            "pandas",
            "statistics",
        ],
    }

    result = route_analysis(state)

    assert result == [
        "pandas",
        "statistics",
    ]


def test_route_fails_when_no_agent_selected():
    state = {
        "selected_agents": [],
    }

    try:
        route_analysis(state)
        assert False, (
            "Expected ValueError when no agents are selected"
        )
    except ValueError as exc:
        assert str(exc) == (
            "Router selected no analysis agents."
        )


def test_analysis_results_are_merged():
    current = {
        "pandas": {
            "result": "pandas analysis",
        }
    }

    update = {
        "statistics": {
            "result": "statistics analysis",
        }
    }

    result = merge_analysis_results(
        current,
        update,
    )

    assert result == {
        "pandas": {
            "result": "pandas analysis",
        },
        "statistics": {
            "result": "statistics analysis",
        },
    }


def test_analysis_results_are_not_overwritten():
    current = {
        "pandas": {
            "result": "pandas analysis",
        }
    }

    update = {
        "statistics": {
            "result": "statistics analysis",
        }
    }

    result = merge_analysis_results(
        current,
        update,
    )

    assert "pandas" in result
    assert "statistics" in result