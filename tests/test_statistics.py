import pandas as pd
import pytest

from analysis.statistics import calculate_correlation

from graph.nodes.statistics_agent import statistics_agent_node


def test_statistics_agent_translates_relationship_question(tmp_path):
    df = pd.DataFrame(
        {
            "Sales_Amount": [10, 20, 30, 40, 50],
            "Cost_of_Goods": [5, 10, 15, 20, 25],
        }
    )

    dataset_path = tmp_path / "sales.csv"
    df.to_csv(dataset_path, index=False)

    state = {
        "user_query": (
            "Is there a relationship between "
            "Sales_Amount and Cost_of_Goods?"
        ),
        "dataset_path": str(dataset_path),
        "analysis_plan": [
            {
                "step": 1,
                "description": (
                    "Calculate the correlation between "
                    "Sales_Amount and Cost_of_Goods."
                ),
                "agent": "statistics",
            }
        ],
        "dataframe_metadata": {
            "row_count": 5,
            "column_count": 2,
            "columns": {
                "Sales_Amount": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 5,
                },
                "Cost_of_Goods": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 5,
                },
            },
            "numeric_columns": [
                "Sales_Amount",
                "Cost_of_Goods",
            ],
            "categorical_columns": [],
            "datetime_columns": [],
        },
    }

    result = statistics_agent_node(state)

    assert "analysis_results" in result
    assert "statistics" in result["analysis_results"]

    statistics_results = result["analysis_results"]["statistics"]

    assert len(statistics_results) == 1

    operation = statistics_results[0]["operation"]
    calculation = statistics_results[0]["result"]

    # Verify what the LLM selected.
    assert operation["operation"] == "correlation"
    assert {
        operation["column_x"],
        operation["column_y"],
    } == {
        "Sales_Amount",
        "Cost_of_Goods",
    }
    assert operation["method"] in {"pearson", "spearman"}

    # Verify the deterministic calculation.
    assert {
        calculation["column_x"],
        calculation["column_y"],
    } == {
        "Sales_Amount",
        "Cost_of_Goods",
    }
    assert calculation["method"] == operation["method"]
    assert calculation["correlation"] == pytest.approx(1.0)
    assert calculation["sample_size"] == 5


def test_statistics_agent_translates_relationship_question(tmp_path):
    df = pd.DataFrame(
        {
            "Sales_Amount": [10, 20, 30, 40, 50],
            "Cost_of_Goods": [5, 10, 15, 20, 25],
        }
    )

    dataset_path = tmp_path / "sales.csv"
    df.to_csv(dataset_path, index=False)

    state = {
        "user_query": (
            "Is there a relationship between "
            "Sales_Amount and Cost_of_Goods?"
        ),
        "dataset_path": str(dataset_path),
        "analysis_plan": [
            {
                "step": 1,
                "description": (
                    "Calculate the correlation between "
                    "Sales_Amount and Cost_of_Goods."
                ),
                "agent": "statistics",
            }
        ],
        "dataframe_metadata": {
            "row_count": 5,
            "column_count": 2,
            "columns": {
                "Sales_Amount": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 5,
                },
                "Cost_of_Goods": {
                    "dtype": "int64",
                    "missing_count": 0,
                    "missing_percentage": 0.0,
                    "unique_count": 5,
                },
            },
            "numeric_columns": [
                "Sales_Amount",
                "Cost_of_Goods",
            ],
            "categorical_columns": [],
            "datetime_columns": [],
        },
    }

    result = statistics_agent_node(state)

    assert "analysis_results" in result
    assert "statistics" in result["analysis_results"]

    statistics_results = result["analysis_results"]["statistics"]

    assert len(statistics_results) == 1

    operation = statistics_results[0]["operation"]
    calculation = statistics_results[0]["result"]

    # Verify what the LLM selected.
    assert operation["operation"] == "correlation"
    assert {
        operation["column_x"],
        operation["column_y"],
    } == {
        "Sales_Amount",
        "Cost_of_Goods",
    }
    assert operation["method"] in {"pearson", "spearman"}

    # Verify the deterministic calculation.
    assert {
        calculation["column_x"],
        calculation["column_y"],
    } == {
        "Sales_Amount",
        "Cost_of_Goods",
    }
    assert calculation["method"] == operation["method"]
    assert calculation["correlation"] == pytest.approx(1.0)
    assert calculation["sample_size"] == 5

def test_pearson_correlation():
    df = pd.DataFrame(
        {
            "sales": [1, 2, 3, 4, 5],
            "profit": [2, 4, 6, 8, 10],
        }
    )

    result = calculate_correlation(
        df,
        column_x="sales",
        column_y="profit",
        method="pearson",
    )

    assert result["correlation"] == pytest.approx(1.0)
    assert result["sample_size"] == 5


def test_correlation_with_missing_values():
    df = pd.DataFrame(
        {
            "sales": [1, 2, None, 4, 5],
            "profit": [2, 4, 6, 8, 10],
        }
    )

    result = calculate_correlation(
        df,
        column_x="sales",
        column_y="profit",
    )

    assert result["sample_size"] == 4


def test_non_numeric_column():
    df = pd.DataFrame(
        {
            "region": ["North", "South", "West"],
            "profit": [100, 200, 300],
        }
    )

    with pytest.raises(ValueError):
        calculate_correlation(
            df,
            column_x="region",
            column_y="profit",
        )


def test_invalid_method():
    df = pd.DataFrame(
        {
            "sales": [1, 2, 3],
            "profit": [2, 4, 6],
        }
    )

    with pytest.raises(ValueError):
        calculate_correlation(
            df,
            column_x="sales",
            column_y="profit",
            method="invalid",
        )