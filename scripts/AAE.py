import os
import csv
import numpy as np

def calculate_aae_for_file(input_filename, input_folder="data/abs_coeff", output_folder="data/AAE"):
    wavelengths = np.array([370, 470, 520, 590, 660, 880, 950])
    os.makedirs(output_folder, exist_ok=True)

    input_path = os.path.join(input_folder, input_filename)
    output_path = os.path.join(output_folder, input_filename)

    with open(input_path, 'r', newline='') as infile, \
         open(output_path, 'w', newline='') as outfile:

        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        header = next(reader)
        # Remove columns 3-9 (index 2 to 8) from output header
        filtered_header = header[:2] + header[9:]
        # Append new "AAE" column
        writer.writerow(filtered_header + ["AAE"])

        for row_num, row in enumerate(reader, start=2):
            try:
                # Extract BC columns for calculation
                y_values = np.array(list(map(float, row[2:9])))

                mask = y_values > 0
                if np.sum(mask) < 2:
                    aae = ""
                else:
                    x = wavelengths[mask]
                    y = y_values[mask]

                    log_x = np.log(x)
                    log_y = np.log(y)

                    coeffs = np.polyfit(log_x, log_y, 1)
                    b = -coeffs[0]
                    aae = abs(b)

                # Build output row excluding cols 3-9
                filtered_row = row[:2] + row[9:]
                writer.writerow(filtered_row + [f"{aae:.4f}" if aae != "" else ""])

            except Exception as e:
                print(f"Error processing row {row_num} in {input_filename}: {e}")
                filtered_row = row[:2] + row[9:]
                writer.writerow(filtered_row + [""])

    print(f"Processed {input_filename} -> saved in {output_folder}")

def calculate_aae_for_all_files(input_folder="data/abs_coeff", output_folder="data/AAE"):
    for filename in os.listdir(input_folder):
        if filename.endswith(".csv"):
            calculate_aae_for_file(filename, input_folder, output_folder)

if __name__ == "__main__":
    calculate_aae_for_all_files()
