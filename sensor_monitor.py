import csv
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

source = filedialog.askopenfilename(
    filetypes=[("CSV files", "*.csv")]
)

if source:
    with open(source, "r", newline="") as f:
        records = list(csv.DictReader(f))

    output = source.replace(
        "practice-data.csv",
        "sensor-results.csv"
    )

    with open(output, "w", newline="") as f:
        fields = list(records[0].keys()) + ["alert"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for row in records:
            row["alert"] = (
                "ABOVE THRESHOLD"
                if int(row["value"]) > int(row["threshold"])
                else "NORMAL"
            )
            writer.writerow(row)

    print("Sensor results created successfully!")
    print("Total records:", len(records))
    print("Output file:", output)
