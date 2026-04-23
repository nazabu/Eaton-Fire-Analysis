import os
import csv

def block_average_rolling(input_filename, input_folder="data/AAE", output_folder="data/block_avg", window_size=10):
    os.makedirs(output_folder, exist_ok=True)

    input_path = os.path.join(input_folder, input_filename)
    output_path = os.path.join(output_folder, input_filename)

    with open(input_path, 'r', newline='') as infile, \
         open(output_path, 'w', newline='') as outfile:

        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        header = next(reader)
        writer.writerow(header + ["block average AAE"])

        values = []
        rows = []

        for row in reader:
            rows.append(row)
            try:
                val = float(row[2])  # column 3
                values.append(val)
            except:
                values.append(None)

        for i, row in enumerate(rows):
            # Calculate average of previous `window_size` values including current, if enough data
            if i + 1 >= window_size:
                window_vals = [v for v in values[i - window_size + 1:i + 1] if v is not None]
                if window_vals:
                    avg = sum(window_vals) / len(window_vals)
                else:
                    avg = ""
            else:
                avg = ""

            writer.writerow(row + [f"{avg:.4f}" if avg != "" else ""])

    print(f"Processed {input_filename} -> saved in {output_folder}")

if __name__ == "__main__":
    # Replace with your actual filename
    block_average_rolling("combined.csv")
