import pandas as pd
import pytest

from analysis.dataframe import (
    group_and_aggregate,
    sort_dataframe,
)


def test_group_and_aggregate_sum():
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "South",
                "North",
                "South",
            ],
            "revenue": [
                100,
                200,
                150,
                50,
            ],
        }
    )

    result = group_and_aggregate(
        df,
        group_by="region",
        aggregation_column="revenue",
        aggregation="sum",
    )

    result = result.sort_values("region").reset_index(drop=True)

    assert result["region"].tolist() == [
        "North",
        "South",
    ]

    assert result["revenue"].tolist() == [
        250,
        250,
    ]


def test_group_and_aggregate_mean():
    df = pd.DataFrame(
        {
            "region": ["North", "North", "South"],
            "revenue": [100, 200, 300],
        }
    )

    result = group_and_aggregate(
        df,
        group_by="region",
        aggregation_column="revenue",
        aggregation="mean",
    )

    north_mean = result.loc[
        result["region"] == "North",
        "revenue",
    ].iloc[0]

    assert north_mean == 150


def test_invalid_column():
    df = pd.DataFrame(
        {
            "region": ["North"],
            "revenue": [100],
        }
    )

    with pytest.raises(ValueError):
        group_and_aggregate(
            df,
            group_by="country",
            aggregation_column="revenue",
            aggregation="sum",
        )


def test_sort_dataframe():
    df = pd.DataFrame(
        {
            "region": ["North", "South", "West"],
            "revenue": [100, 300, 200],
        }
    )

    result = sort_dataframe(
        df,
        column="revenue",
        descending=True,
    )

    assert result["region"].tolist() == [
        "South",
        "West",
        "North",
    ]