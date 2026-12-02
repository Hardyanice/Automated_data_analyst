from graph.state import AnalystState


def test_analyst_state():
    state: AnalystState = {
        "user_query": "Which region generated the most revenue?",
        "dataset_path": "data/sample/sales.csv",
    }

    assert state["user_query"] == "Which region generated the most revenue?"
    assert state["dataset_path"] == "data/sample/sales.csv"