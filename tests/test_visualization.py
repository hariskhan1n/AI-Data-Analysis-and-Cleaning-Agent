
from app.data_loader import select_dataset, load_dataset
from app.visualizer import generate_visualization

file_path = select_dataset()
df = load_dataset(file_path)

print("\n========== BAR CHART ==========")
print(generate_visualization(
    df,
    chart_type="bar",
    x_column="country",
    y_column="id"
))

print("\n========== HISTOGRAM ==========")
print(generate_visualization(
    df,
    chart_type="histogram",
    x_column="id"
))

print("\n========== BOX PLOT ==========")
print(generate_visualization(
    df,
    chart_type="box",
    x_column="country",
    y_column="id"
))
