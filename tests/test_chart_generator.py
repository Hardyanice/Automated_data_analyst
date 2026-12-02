import pandas as pd
import pytest

from visualization.chart_generator import create_chart


def test_bar_chart():
    df = pd.DataFrame(
        {
            "region": ["North", "South"],
            "revenue": [250, 180],
        }
    )

    chart = create_chart(
        df,
        chart_type="bar",
        x_column="region",
        y_column="revenue",
    )

    assert chart["chart_type"] == "bar"
    assert chart["x_column"] == "region"
    assert chart["y_column"] == "revenue"
    assert chart["aggregation"] == "none"

    assert chart["data"] == [
        {"region": "North", "revenue": 250},
        {"region": "South", "revenue": 180},
    ]


def test_bar_chart_with_sum():
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "North",
                "South",
            ],
            "revenue": [
                100,
                150,
                200,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="bar",
        x_column="region",
        y_column="revenue",
        aggregation="sum",
    )

    assert chart["chart_type"] == "bar"
    assert chart["aggregation"] == "sum"

    assert chart["data"] == [
        {"region": "North", "revenue": 250},
        {"region": "South", "revenue": 200},
    ]


def test_bar_chart_with_mean():
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "North",
                "South",
            ],
            "revenue": [
                100,
                200,
                300,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="bar",
        x_column="region",
        y_column="revenue",
        aggregation="mean",
    )

    assert chart["chart_type"] == "bar"
    assert chart["aggregation"] == "mean"

    assert chart["data"] == [
        {"region": "North", "revenue": 150.0},
        {"region": "South", "revenue": 300.0},
    ]


def test_bar_chart_with_median():
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "North",
                "North",
                "South",
            ],
            "revenue": [
                100,
                200,
                300,
                400,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="bar",
        x_column="region",
        y_column="revenue",
        aggregation="median",
    )

    assert chart["chart_type"] == "bar"
    assert chart["aggregation"] == "median"

    assert chart["data"] == [
        {"region": "North", "revenue": 200.0},
        {"region": "South", "revenue": 400.0},
    ]


def test_bar_chart_with_count():
    df = pd.DataFrame(
        {
            "region": [
                "North",
                "North",
                "South",
            ],
            "revenue": [
                100,
                150,
                200,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="bar",
        x_column="region",
        y_column="none",
        aggregation="count",
    )

    assert chart["chart_type"] == "bar"
    assert chart["x_column"] == "region"
    assert chart["y_column"] == "count"
    assert chart["aggregation"] == "count"

    assert chart["data"] == [
        {"region": "North", "count": 2},
        {"region": "South", "count": 1},
    ]


def test_line_chart():
    df = pd.DataFrame(
        {
            "month": [
                "January",
                "February",
                "March",
            ],
            "revenue": [
                100,
                150,
                200,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="line",
        x_column="month",
        y_column="revenue",
    )

    assert chart["chart_type"] == "line"
    assert chart["x_column"] == "month"
    assert chart["y_column"] == "revenue"
    assert chart["aggregation"] == "none"

    assert chart["data"] == [
        {"month": "January", "revenue": 100},
        {"month": "February", "revenue": 150},
        {"month": "March", "revenue": 200},
    ]


def test_line_chart_with_sum():
    df = pd.DataFrame(
        {
            "month": [
                "January",
                "January",
                "February",
            ],
            "revenue": [
                100,
                150,
                200,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="line",
        x_column="month",
        y_column="revenue",
        aggregation="sum",
    )

    assert chart["chart_type"] == "line"
    assert chart["aggregation"] == "sum"

    assert chart["data"] == [
        {"month": "February", "revenue": 200},
        {"month": "January", "revenue": 250},
    ]


def test_line_chart_with_count():
    df = pd.DataFrame(
        {
            "month": [
                "January",
                "January",
                "February",
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="line",
        x_column="month",
        y_column="none",
        aggregation="count",
    )

    assert chart["chart_type"] == "line"
    assert chart["y_column"] == "count"
    assert chart["aggregation"] == "count"

    assert chart["data"] == [
        {"month": "February", "count": 1},
        {"month": "January", "count": 2},
    ]


def test_scatter_chart():
    df = pd.DataFrame(
        {
            "revenue": [
                100,
                200,
                300,
            ],
            "profit": [
                20,
                50,
                80,
            ],
        }
    )

    chart = create_chart(
        df,
        chart_type="scatter",
        x_column="revenue",
        y_column="profit",
    )

    assert chart["chart_type"] == "scatter"
    assert chart["x_column"] == "revenue"
    assert chart["y_column"] == "profit"
    assert chart["aggregation"] == "none"

    assert chart["data"] == [
        {"revenue": 100, "profit": 20},
        {"revenue": 200, "profit": 50},
        {"revenue": 300, "profit": 80},
    ]


def test_histogram_chart():
    df = pd.DataFrame(
        {
            "revenue": [
                100,
                150,
                200,
                250,
            ]
        }
    )

    chart = create_chart(
        df,
        chart_type="histogram",
        x_column="revenue",
        y_column="none",
    )

    assert chart["chart_type"] == "histogram"
    assert chart["x_column"] == "revenue"
    assert chart["y_column"] == "none"
    assert chart["aggregation"] == "none"

    assert chart["data"] == [
        {"revenue": 100},
        {"revenue": 150},
        {"revenue": 200},
        {"revenue": 250},
    ]


def test_invalid_column():
    df = pd.DataFrame(
        {
            "region": ["North"],
            "revenue": [100],
        }
    )

    with pytest.raises(ValueError):
        create_chart(
            df,
            chart_type="bar",
            x_column="country",
            y_column="revenue",
        )


def test_invalid_y_column():
    df = pd.DataFrame(
        {
            "region": ["North"],
            "revenue": [100],
        }
    )

    with pytest.raises(ValueError):
        create_chart(
            df,
            chart_type="bar",
            x_column="region",
            y_column="profit",
        )


def test_invalid_chart_type():
    df = pd.DataFrame(
        {
            "region": ["North"],
            "revenue": [100],
        }
    )

    with pytest.raises(ValueError):
        create_chart(
            df,
            chart_type="pie",
            x_column="region",
            y_column="revenue",
        )


def test_invalid_aggregation():
    df = pd.DataFrame(
        {
            "region": ["North"],
            "revenue": [100],
        }
    )

    with pytest.raises(ValueError):
        create_chart(
            df,
            chart_type="bar",
            x_column="region",
            y_column="revenue",
            aggregation="mode",
        )

        

"""
def test_scatter_with_aggregation_is_rejected():
    df = pd.DataFrame(
        {
            "revenue": [100, 200],
            "profit": [20, 50],
        }
    )

    with pytest.raises(ValueError):
        create_chart(
            df,
            chart_type="scatter",
            x_column="revenue",
            y_column="profit",
            aggregation="mean",
        )


def test_histogram_with_y_column_is_rejected():
    df = pd.DataFrame(
        {
            "revenue": [100, 200],
            "profit": [20, 50],
        }
    )

    with pytest.raises(ValueError):
        create_chart(
            df,
            chart_type="histogram",
            x_column="revenue",
            y_column="profit",
        )
"""