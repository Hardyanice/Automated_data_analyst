from pathlib import Path

import pandas as pd


def load_dataframe(dataset_path: str) -> pd.DataFrame:
    """Load a supported dataset."""

    path = Path(dataset_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}"
        )

    suffix = path.suffix.lower()

    if suffix == ".csv":
        return pd.read_csv(path)

    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)

    if suffix == ".parquet":
        return pd.read_parquet(path)

    raise ValueError(
        f"Unsupported dataset format: {suffix}"
    )


def group_and_aggregate(
    df: pd.DataFrame,
    group_by: str,
    aggregation_column: str,
    aggregation: str,
) -> pd.DataFrame:
    """Group a DataFrame and perform a deterministic aggregation."""

    if group_by not in df.columns:
        raise ValueError(
            f"Column not found: {group_by}"
        )

    if aggregation_column not in df.columns:
        raise ValueError(
            f"Column not found: {aggregation_column}"
        )

    allowed_aggregations = {
        "sum",
        "mean",
        "median",
        "min",
        "max",
        "count",
    }

    if aggregation not in allowed_aggregations:
        raise ValueError(
            f"Unsupported aggregation: {aggregation}"
        )

    if aggregation == "count":
        result = (
            df.groupby(group_by)[aggregation_column]
            .count()
            .reset_index(name="count")
        )
    else:
        result = (
            df.groupby(group_by)[aggregation_column]
            .agg(aggregation)
            .reset_index()
        )

    return result


def sort_dataframe(
    df: pd.DataFrame,
    column: str,
    descending: bool = True,
) -> pd.DataFrame:
    """Sort a DataFrame by a column."""

    if column not in df.columns:
        raise ValueError(
            f"Column not found: {column}"
        )

    return df.sort_values(
        by=column,
        ascending=not descending,
    ).reset_index(drop=True)