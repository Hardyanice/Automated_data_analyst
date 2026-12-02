from graph.nodes import insight_agent


def test_insight_synthesizer_node(monkeypatch):
    def mock_chat_json(messages, schema):
        return {
            "insights": [
                {
                    "claim": "North generated the highest revenue.",
                    "supporting_evidence": (
                        "North generated 250000 in total revenue."
                    ),
                    "analysis_source": "pandas",
                    "confidence": "high",
                }
            ]
        }

    monkeypatch.setattr(
        insight_agent,
        "chat_json",
        mock_chat_json,
    )

    state = {
        "user_query": "Which region generated the most revenue?",
        "analysis_plan": [
            {
                "step": 1,
                "description": "Group revenue by region",
                "agent": "pandas",
            }
        ],
        "analysis_results": {
            "pandas": [
                {
                    "operation": {
                        "operation": "group_aggregate",
                        "group_by": "region",
                        "aggregation_column": "revenue",
                        "aggregation": "sum",
                    },
                    "result": [
                        {
                            "region": "North",
                            "revenue": 250000,
                        },
                        {
                            "region": "South",
                            "revenue": 180000,
                        },
                    ],
                }
            ]
        },
    }

    result = insight_agent.insight_synthesizer_node(state)

    assert "insights" in result
    assert len(result["insights"]) == 1

    insight = result["insights"][0]

    assert insight["claim"] == (
        "North generated the highest revenue."
    )

    assert insight["analysis_source"] == "pandas"
    assert insight["confidence"] == "high"