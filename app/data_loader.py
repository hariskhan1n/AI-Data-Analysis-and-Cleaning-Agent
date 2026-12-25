
import pandas as pd
import tkinter as tk
from tkinter import filedialog


def select_dataset():

    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Select Dataset",
        filetypes=[
            ("CSV and Excel Files", "*.csv *.xlsx *.xls"),
            ("CSV Files", "*.csv"),
            ("Excel Files", "*.xlsx *.xls")
        ]
    )

    root.destroy()

    if not file_path:
        raise ValueError("No dataset selected.")

    return file_path


def load_dataset(file_path):

    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)

    elif file_path.endswith((".xlsx", ".xls")):
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported file format.")

    if df.empty:
        raise ValueError("The selected dataset is empty.")

    # Automatically detect date columns
    for column in df.columns:

        if "date" in column.lower():
            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    return df
