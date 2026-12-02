import pandas as pd

from graph.nodes.profiler import (
    load_dataset,
    profile_dataframe,
    profiler_node,
)


def test_profile_dataframe():
    df = pd.DataFrame(
        {
            "region": ["North", "South", "North"],
            "revenue": [100, 200, 150],
            "customer": ["A", "B", "A"],
        }
    )

    metadata = profile_dataframe(df)

    assert metadata["row_count"] == 3
    assert metadata["column_count"] == 3

    assert "revenue" in metadata["numeric_columns"]
    assert "region" in metadata["categorical_columns"]

    assert metadata["columns"]["revenue"]["missing_count"] == 0
    assert metadata["columns"]["region"]["unique_count"] == 2


def test_load_csv(tmp_path):
    csv_path = tmp_path / "samsales.csv"

    df = pd.DataFrame(
        {
            "region": ["North", "South"],
            "revenue": [100, 200],
        }
    )

    df.to_csv(csv_path, index=False)

    loaded_df = load_dataset(str(csv_path))

    assert len(loaded_df) == 2
    assert list(loaded_df.columns) == [
        "region",
        "revenue",
    ]


def test_profiler_node(tmp_path):
    csv_path = tmp_path / "samsales.csv"

    df = pd.DataFrame(
        {
            "region": ["North", "South"],
            "revenue": [100, 200],
        }
    )

    df.to_csv(csv_path, index=False)

    state = {
        "user_query": "Which region generated the most revenue?",
        "dataset_path": str(csv_path),
    }

    result = profiler_node(state)

    assert "dataframe_metadata" in result
    assert result["dataframe_metadata"]["row_count"] == 2