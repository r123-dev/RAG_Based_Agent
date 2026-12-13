
import pandas as pd


SUPPORTED_CHARTS = {
    "bar",
    "line",
    "pie",
    "scatter"
}


def create_chart(
    data: list[dict],
    x_column: str,
    y_columns: list[str],
    chart_type: str = "bar"
) -> dict:
    """
    Generate frontend-friendly chart configuration.

    Args:
        data: SQL or analysis results.
        x_column: Column used for x-axis labels.
        y_columns: Numeric columns used as chart series.
        chart_type: bar, line, pie or scatter.
    """

    if not data:
        raise ValueError("No data available for visualization.")

    if chart_type not in SUPPORTED_CHARTS:
        raise ValueError("Unsupported chart type.")

    df = pd.DataFrame(data)

    required_columns = [x_column] + y_columns

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Column not found: {column}")

    for column in y_columns:
        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError(
                f"Chart value column must be numeric: {column}"
            )

    # Prepare chart series.
    datasets = []

    for column in y_columns:
        datasets.append({
            "label": column,
            "data": df[column].where(df[column].notna(), None).tolist()
        })

    chart_config = {
        "chart_type": chart_type,
        "x_key": x_column,
        "labels": df[x_column].astype(str).tolist(),
        "datasets": datasets
    }

    return chart_config


def create_chart_from_grouped_data(
    data: list[dict],
    group_column: str,
    value_column: str,
    chart_type: str = "bar"
) -> dict:
    """
    Create a chart from grouped aggregation results.
    """

    return create_chart(
        data=data,
        x_column=group_column,
        y_columns=[value_column],
        chart_type=chart_type
    )
