import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def render_chart(chart: dict) -> go.Figure:
    """Create a Plotly figure from the deterministic chart specification."""

    chart_type = chart["chart_type"]
    x_column = chart["x_column"]
    y_column = chart["y_column"]
    aggregation = chart["aggregation"]

    df = pd.DataFrame(chart["data"])

    if chart_type == "bar":
        fig = px.bar(
            df,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}",
            text=y_column,
        )

    elif chart_type == "line":
        fig = px.line(
            df,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}",
            markers=True,
        )

    elif chart_type == "scatter":
        fig = px.scatter(
            df,
            x=x_column,
            y=y_column,
            title=f"{y_column} vs {x_column}",
        )

    elif chart_type == "histogram":
        fig = px.histogram(
            df,
            x=x_column,
            title=f"Distribution of {x_column}",
        )

    else:
        raise ValueError(
            f"Unsupported chart type: {chart_type}"
        )

    fig.update_layout(
        height=500,
        margin=dict(
            l=40,
            r=40,
            t=70,
            b=40,
        ),
    )

    if chart_type == "bar":
        fig.update_traces(
            texttemplate="%{text:,.2f}",
            textposition="outside",
        )

    if aggregation != "none":
        fig.update_layout(
            title=f"{y_column} by {x_column} ({aggregation})"
        )

    return fig