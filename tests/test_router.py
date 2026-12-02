from graph.nodes import router


def test_router_node(monkeypatch):
    def mock_chat_json(messages, schema):
        return {
            "selected_agents": [
                "pandas",
                "statistics",
            ]
        }

    monkeypatch.setattr(
        router,
        "chat_json",
        mock_chat_json,
    )

    state = {
        "user_query": (
            "Which region generated the most revenue, "
            "and is revenue correlated with cost?"
        ),
        "analysis_plan": [
            {
                "step": 1,
                "description": "Group revenue by region",
                "agent": "pandas",
            },
            {
                "step": 2,
                "description": "Calculate correlation between revenue and cost",
                "agent": "statistics",
            },
        ],
        "dataframe_metadata": {
            "row_count": 100,
            "column_count": 5,
            "numeric_columns": [
                "revenue",
                "cost",
            ],
            "categorical_columns": [
                "region",
            ],
            "datetime_columns": [],
        },
    }

    result = router.router_node(state)

    assert result["selected_agents"] == [
        "pandas",
        "statistics",
    ]