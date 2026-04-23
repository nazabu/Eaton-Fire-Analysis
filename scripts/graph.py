import os
import csv
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.dates import DateFormatter, AutoDateLocator
from datetime import datetime
import matplotlib.ticker as ticker

def plot_column4_vs_column1(input_filename, input_folder="data/block_avg", output_folder="outputs/plots"):
    os.makedirs(output_folder, exist_ok=True)

    input_path = os.path.join(input_folder, input_filename)
    output_path_png = os.path.join(output_folder, os.path.splitext(input_filename)[0] + ".png")
    output_path_pdf = os.path.join(output_folder, os.path.splitext(input_filename)[0] + ".pdf")

    x_vals = []
    y_vals = []

    with open(input_path, 'r', newline='') as infile:
        reader = csv.reader(infile)
        header = next(reader)

        for row_number, row in enumerate(reader, start=2):
            if len(row) < 4:
                continue
            x_raw = row[0]
            y_str = row[3]

            try:
                y = float(y_str)
            except ValueError:
                continue

            try:
                x_date = datetime.strptime(x_raw, "%Y-%m-%d")
                x_vals.append(x_date)
            except Exception:
                x_vals.append(x_raw)

            y_vals.append(y)

    if not x_vals or not y_vals:
        print("No valid data found to plot.")
        return

    plt.figure(figsize=(12, 6), dpi=300)

    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "Palatino", "Georgia"],
        "mathtext.fontset": "dejavuserif",
        "axes.labelsize": 14,
        "axes.labelweight": 'bold',
        "axes.titlesize": 16,
        "xtick.labelsize": 12,
        "ytick.labelsize": 12,
        "lines.linewidth": 1.2,
        "lines.markersize": 5,
        "grid.color": "0.85",
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
        "axes.grid": True,
        "figure.autolayout": True,
    })

    # Use lighter blue color for line and markers
    plt.plot(x_vals, y_vals, marker='o', linestyle='-', color='#4a90e2', alpha=0.75)

    plt.xlabel(header[0], labelpad=10)
    plt.ylabel(header[3], labelpad=10)
    plt.title(f"{header[3]} vs. {header[0]}")

    ax = plt.gca()

    if isinstance(x_vals[0], datetime):
        ax.xaxis.set_major_locator(AutoDateLocator())
        ax.xaxis.set_major_formatter(DateFormatter('%Y-%m-%d'))
        plt.xticks(rotation=45, ha='right')

        # Stretch x-axis limits a bit (5% padding)
        x_min = min(x_vals)
        x_max = max(x_vals)
        delta = (x_max - x_min).total_seconds() * 0.05
        ax.set_xlim(x_min - pd.Timedelta(seconds=delta), x_max + pd.Timedelta(seconds=delta))

    else:
        plt.xticks(rotation=45, ha='right')
        if len(x_vals) > 20:
            step = max(1, len(x_vals)//20)
            plt.xticks(ticks=x_vals[::step], labels=x_vals[::step])

    plt.tight_layout()
    plt.savefig(output_path_png)
    plt.savefig(output_path_pdf)
    plt.close()

    print(f"Plot saved to:\n{output_path_png}\n{output_path_pdf}")

if __name__ == "__main__":
    plot_column4_vs_column1("combined.csv")
