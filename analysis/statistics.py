import pandas as pd


def calculate_correlation(
    df: pd.DataFrame,
    column_x: str,
    column_y: str,
    method: str = "pearson",
) -> dict:
    """Calculate the correlation between two numeric columns."""

    if column_x not in df.columns:
        raise ValueError(f"Column not found: {column_x}")

    if column_y not in df.columns:
        raise ValueError(f"Column not found: {column_y}")

    if not pd.api.types.is_numeric_dtype(df[column_x]):
        raise ValueError(
            f"Column must be numeric: {column_x}"
        )

    if not pd.api.types.is_numeric_dtype(df[column_y]):
        raise ValueError(
            f"Column must be numeric: {column_y}"
        )

    if method not in {"pearson", "spearman"}:
        raise ValueError(
            f"Unsupported correlation method: {method}"
        )

    clean_data = df[[column_x, column_y]].dropna()

    if len(clean_data) < 2:
        raise ValueError(
            "At least two complete observations are required."
        )

    correlation = clean_data[column_x].corr(
        clean_data[column_y],
        method=method,
    )

    return {
        "column_x": column_x,
        "column_y": column_y,
        "method": method,
        "correlation": float(correlation),
        "sample_size": int(len(clean_data)),
    }