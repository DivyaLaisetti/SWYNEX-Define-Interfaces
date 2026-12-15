import csv
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select practice-data.csv",
    filetypes=[("CSV files", "*.csv")]
)

if not file_path:
    print("No file selected")
else:
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    required = [
        "sample_id", "timestamp", "sensor",
        "value", "threshold", "status"
    ]

    print("Total records:", len(records))
    print("Checking data...")

    errors = []

    for i, row in enumerate(records, start=2):
        if any(row.get(col) is None or
               not row[col].strip() for col in required):
            errors.append(f"Row {i}: Missing data")
            continue

        try:
            int(row["value"])
            int(row["threshold"])
        except ValueError:
            errors.append(f"Row {i}: Invalid number")

    if errors:
        print("Validation errors:")
        for error in errors:
            print(error)
    else:
        print("All records passed basic validation!")

    print("Validation completed.")
