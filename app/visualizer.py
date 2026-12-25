
import matplotlib.pyplot as plt
import seaborn as sns


def generate_visualization(df, chart_type, x_column, y_column=None):

    # Validate x column
    if x_column not in df.columns:
        raise ValueError(f"Column '{x_column}' does not exist.")

    # Validate y column when required
    if chart_type in ["bar", "line", "scatter", "box"]:

        if y_column is None:
            raise ValueError("A y_column is required for this chart.")

        if y_column not in df.columns:
            raise ValueError(f"Column '{y_column}' does not exist.")

    plt.figure(figsize=(10, 6))

    # Bar chart
    if chart_type == "bar":
        sns.barplot(data=df, x=x_column, y=y_column)

    # Line chart
    elif chart_type == "line":
        sns.lineplot(data=df, x=x_column, y=y_column)

    # Scatter plot
    elif chart_type == "scatter":
        sns.scatterplot(data=df, x=x_column, y=y_column)

    # Histogram
    elif chart_type == "histogram":
        sns.histplot(data=df, x=x_column, kde=True)

    # Box plot
    elif chart_type == "box":
        sns.boxplot(data=df, x=x_column, y=y_column)

    else:
        plt.close()
        raise ValueError("Unsupported chart type.")

    plt.title(f"{chart_type.title()} Chart")
    plt.xlabel(x_column)
    
    if y_column:
        plt.ylabel(y_column)

    plt.tight_layout()
    plt.show()

    return f"{chart_type.title()} chart generated successfully."
