
def create_chart_config(
    labels: list,
    values: list,
    chart_type: str = "bar"
):
    return {
        "chart_type": chart_type,
        "labels": labels,
        "datasets": [
            {
                "label": "Sales",
                "data": values
            }
        ]
    }
