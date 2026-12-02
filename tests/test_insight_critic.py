import pandas as pd

from graph.nodes.insight_critic import insight_critic_node


def test_insight_critic_evaluates_insight(tmp_path):
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "North",
                "South",
                "South",
                "East",
                "West",
            ],
            "revenue": [
                100,
                150,
                200,
                180,
                120,
                90,
            ],
        }
    )

    dataset_path = tmp_path / "sales.csv"
    df.to_csv(dataset_path, index=False)

    state = {
        "user_query": (
            "Which region has the highest total revenue?"
        ),
        "dataset_path": str(dataset_path),
        "dataframe_metadata": {
            "row_count": 6,
            "column_count": 2,
            "columns": {
                "region": {
                    "dtype": "object",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 4,
                },
                "revenue": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 6,
                },
            },
            "numeric_columns": [
                "revenue",
            ],
            "categorical_columns": [
                "region",
            ],
            "datetime_columns": [],
        },
        "analysis_results": {
            "pandas": [
                {
                    "operation": "group_aggregate",
                    "group_by": "region",
                    "aggregation_column": "revenue",
                    "aggregation": "sum",
                    "result": [
                        {
                            "region": "East",
                            "revenue": 120,
                        },
                        {
                            "region": "North",
                            "revenue": 250,
                        },
                        {
                            "region": "South",
                            "revenue": 380,
                        },
                        {
                            "region": "West",
                            "revenue": 90,
                        },
                    ],
                }
            ]
        },
        "insights": [
            {
                "claim": (
                    "South has the highest total revenue."
                ),
                "supporting_evidence": (
                    "South has total revenue of 380."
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
                    "x_column": "region",
                    "y_column": "revenue",
                    "aggregation": "sum",
                    "data": [
                        {
                            "region": "East",
                            "revenue": 120,
                        },
                        {
                            "region": "North",
                            "revenue": 250,
                        },
                        {
                            "region": "South",
                            "revenue": 380,
                        },
                        {
                            "region": "West",
                            "revenue": 90,
                        },
                    ],
                },
            }
        ],
    }

    result = insight_critic_node(state)

    assert "critic_results" in result
    assert len(result["critic_results"]) >= 1

    for critic_result in result["critic_results"]:
        assert "insight_index" in critic_result
        assert "status" in critic_result
        assert "reason" in critic_result

        assert critic_result["insight_index"] == 0

        assert critic_result["status"] in {
            "supported",
            "questionable",
            "unsupported",
        }

        assert isinstance(
            critic_result["reason"],
            str,
        )
        assert critic_result["reason"]


def test_insight_critic_detects_contradictory_insight(
    tmp_path,
):
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "South",
            ],
            "revenue": [
                250,
                380,
            ],
        }
    )

    dataset_path = tmp_path / "sales.csv"
    df.to_csv(dataset_path, index=False)

    state = {
        "user_query": (
            "Which region has the highest total revenue?"
        ),
        "dataset_path": str(dataset_path),
        "dataframe_metadata": {
            "row_count": 2,
            "column_count": 2,
            "columns": {
                "region": {
                    "dtype": "object",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 2,
                },
                "revenue": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 2,
                },
            },
            "numeric_columns": ["revenue"],
            "categorical_columns": ["region"],
            "datetime_columns": [],
        },
        "analysis_results": {
            "pandas": [
                {
                    "operation": "group_aggregate",
                    "group_by": "region",
                    "aggregation_column": "revenue",
                    "aggregation": "sum",
                    "result": [
                        {
                            "region": "North",
                            "revenue": 250,
                        },
                        {
                            "region": "South",
                            "revenue": 380,
                        },
                    ],
                }
            ]
        },
        "insights": [
            {
                "claim": (
                    "North has the highest total revenue."
                ),
                "supporting_evidence": (
                    "North has total revenue of 250."
                ),
                "analysis_source": "pandas",
                "confidence": "high",
            }
        ],
        "evidence": [],
        "charts": [],
    }

    result = insight_critic_node(state)

    assert "critic_results" in result
    assert len(result["critic_results"]) >= 1

    critic_result = result["critic_results"][0]

    assert critic_result["insight_index"] == 0
    assert critic_result["status"] in {
        "questionable",
        "unsupported",
    }