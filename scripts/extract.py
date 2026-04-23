import os
import csv

def extract_dat_to_csv(input_folder="data/raw", output_folder="data/extracted"):
    os.makedirs(output_folder, exist_ok=True)

    # Zero-based column indices for columns: 1,2,41,44,47,50,53,56,59
    selected_cols = [0, 1, 40, 43, 46, 49, 52, 55, 58]

    for filename in os.listdir(input_folder):
        if filename.endswith(".dat"):
            input_path = os.path.join(input_folder, filename)
            output_filename = os.path.splitext(filename)[0] + ".csv"
            output_path = os.path.join(output_folder, output_filename)

            with open(input_path, 'r') as infile, open(output_path, 'w', newline='') as outfile:
                lines = infile.readlines()

                # Write header from line 9 (index 8)
                header_line = lines[8].strip().split()
                selected_header = [header_line[i] for i in selected_cols]

                writer = csv.writer(outfile, delimiter=',', quoting=csv.QUOTE_MINIMAL)
                writer.writerow(selected_header)

                # Write data rows starting from line 9 (index 8)
                for line in lines[8:]:
                    parts = line.strip().split()
                    if len(parts) < max(selected_cols) + 1:
                        continue
                    selected_parts = [parts[i] for i in selected_cols]
                    writer.writerow(selected_parts)

            print(f"Extracted {filename} -> {output_filename}")

if __name__ == "__main__":
    extract_dat_to_csv()
