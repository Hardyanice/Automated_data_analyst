import pandas as pd

from graph.nodes.evidence_agent import evidence_agent_node


def test_evidence_agent_generates_valid_chart_evidence(
    tmp_path,
):
    # Create a small dataset for the test.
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
            "profit": [
                20,
                30,
                40,
                35,
                25,
                15,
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
            "column_count": 3,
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
                "profit": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 6,
                },
            },
            "numeric_columns": [
                "revenue",
                "profit",
            ],
            "categorical_columns": [
                "region",
            ],
            "datetime_columns": [],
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
    }

    result = evidence_agent_node(state)

    assert "evidence" in result
    assert "charts" in result

    assert len(result["evidence"]) >= 1
    assert len(result["charts"]) >= 1

    for evidence in result["evidence"]:
        assert "insight_index" in evidence
        assert "chart_id" in evidence
        assert "evidence_type" in evidence
        assert "chart_type" in evidence
        assert "x_column" in evidence
        assert "y_column" in evidence
        assert "aggregation" in evidence

        assert evidence["insight_index"] == 0

        assert evidence["evidence_type"] in {
            "categorical_comparison",
            "time_trend",
            "numeric_relationship",
            "distribution",
        }

        assert evidence["chart_type"] in {
            "bar",
            "line",
            "scatter",
            "histogram",
        }

        assert evidence["x_column"] in df.columns

        assert evidence["y_column"] == "none" or (
            evidence["y_column"] in df.columns
        )

        assert evidence["aggregation"] in {
            "none",
            "sum",
            "mean",
            "median",
            "count",
        }

    for chart_entry in result["charts"]:
        assert "chart_id" in chart_entry
        assert "insight_index" in chart_entry
        assert "chart" in chart_entry

        chart = chart_entry["chart"]

        assert chart["chart_type"] in {
            "bar",
            "line",
            "scatter",
            "histogram",
        }

        assert chart["x_column"] in df.columns

        assert chart["y_column"] == "none" or (
            chart["y_column"] in df.columns
            or chart["y_column"] == "count"
        )

        assert chart["aggregation"] in {
            "none",
            "sum",
            "mean",
            "median",
            "count",
        }

        assert isinstance(chart["data"], list)