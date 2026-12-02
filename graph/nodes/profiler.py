from pathlib import Path

import pandas as pd

from graph.state import AnalystState


def load_dataset(dataset_path: str) -> pd.DataFrame:
    """Load a supported dataset into a Pandas DataFrame."""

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


def profile_dataframe(df: pd.DataFrame) -> dict:
    """Generate deterministic metadata about a DataFrame."""

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    datetime_columns = df.select_dtypes(
        include="datetime"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "str", "category", "bool"]
    ).columns.tolist()

    columns = {}

    for column in df.columns:
        columns[column] = {
            "dtype": str(df[column].dtype),
            "missing_count": int(df[column].isna().sum()),
            "missing_percentage": float(
                df[column].isna().mean() * 100
            ),
            "unique_count": int(
                df[column].nunique(dropna=True)
            ),
        }

    return {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "columns": columns,
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "datetime_columns": datetime_columns,
    }


def profiler_node(state: AnalystState) -> dict:
    """Load and profile the user's dataset."""

    dataset_path = state["dataset_path"]

    df = load_dataset(dataset_path)
    metadata = profile_dataframe(df)

    return {
        "dataframe_metadata": metadata,
    }