import json

import pandas as pd


def create_chart(
    df: pd.DataFrame,
    chart_type: str,
    x_column: str,
    y_column: str,
    aggregation: str = "none",
) -> dict:
    """Create a JSON-serializable chart specification."""

    if x_column not in df.columns:
        raise ValueError(
            f"Column not found: {x_column}"
        )

    if y_column != "none" and y_column not in df.columns:
        raise ValueError(
            f"Column not found: {y_column}"
        )

    plot_df = df.copy()

    if aggregation != "none":
        if aggregation not in {
            "sum",
            "mean",
            "median",
            "count",
        }:
            raise ValueError(
                f"Unsupported aggregation: {aggregation}"
            )

        if aggregation == "count":
            plot_df = (
                plot_df.groupby(x_column)
                .size()
                .reset_index(name="count")
            )

            y_column = "count"

        else:
            plot_df = (
                plot_df.groupby(x_column)[y_column]
                .agg(aggregation)
                .reset_index()
            )

    # Bar chart
    if chart_type == "bar":
        return {
            "chart_type": "bar",
            "x_column": x_column,
            "y_column": y_column,
            "aggregation": aggregation,
            "data": json.loads(
                plot_df.to_json(
                    orient="records",
                    date_format="iso",
                )
            ),
        }

    # Line chart
    if chart_type == "line":
        return {
            "chart_type": "line",
            "x_column": x_column,
            "y_column": y_column,
            "aggregation": aggregation,
            "data": json.loads(
                plot_df.to_json(
                    orient="records",
                    date_format="iso",
                )
            ),
        }

    # Scatter chart
    if chart_type == "scatter":
        return {
            "chart_type": "scatter",
            "x_column": x_column,
            "y_column": y_column,
            "aggregation": aggregation,
            "data": json.loads(
                plot_df.to_json(
                    orient="records",
                    date_format="iso",
                )
            ),
        }

    # Histogram
    if chart_type == "histogram":
        return {
            "chart_type": "histogram",
            "x_column": x_column,
            "y_column": "none",
            "aggregation": "none",
            "data": json.loads(
                plot_df[[x_column]].to_json(
                    orient="records",
                    date_format="iso",
                )
            ),
        }

    raise ValueError(
        f"Unsupported chart type: {chart_type}"
    )