from graph.nodes.report_generator import report_generator_node


def test_report_generator_creates_report():
    state = {
        "user_query": (
            "Which region generated the most sales?"
        ),
        "analysis_results": {
            "pandas": [
                {
                    "operation": "group_aggregate",
                    "group_by": "Region",
                    "aggregation_column": "Sales_Amount",
                    "aggregation": "sum",
                    "result": [
                        {
                            "Region": "South",
                            "Sales_Amount": 380000,
                        },
                        {
                            "Region": "North",
                            "Sales_Amount": 316170,
                        },
                        {
                            "Region": "West",
                            "Sales_Amount": 218053.5,
                        },
                    ],
                }
            ]
        },
        "insights": [
            {
                "claim": (
                    "South generated the highest total sales."
                ),
                "supporting_evidence": (
                    "South had total sales of 380000."
                ),
                "analysis_source": "pandas",
                "confidence": "high",
            }
        ],
        "evidence": [
            {
                "insight_index": 0,
                "chart_id": "chart_1",
                "evidence_type": "categorical_comparison",
            }
        ],
        "charts": [
            {
                "chart_id": "chart_1",
                "insight_index": 0,
                "chart": {
                    "chart_type": "bar",
                    "x_column": "Region",
                    "y_column": "Sales_Amount",
                    "aggregation": "sum",
                    "data": [
                        {
                            "Region": "South",
                            "Sales_Amount": 380000,
                        },
                        {
                            "Region": "North",
                            "Sales_Amount": 316170,
                        },
                        {
                            "Region": "West",
                            "Sales_Amount": 218053.5,
                        },
                    ],
                },
            }
        ],
        "critic_results": [
            {
                "insight_index": 0,
                "status": "supported",
                "reason": (
                    "The claim is consistent with the "
                    "deterministic analysis and chart evidence."
                ),
            }
        ],
    }

    result = report_generator_node(state)

    assert "final_report" in result
    assert isinstance(result["final_report"], str)
    assert result["final_report"].strip()