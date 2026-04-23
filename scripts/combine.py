import os
import csv

def combine_csv_files(input_folder="data/extracted", output_folder="data/combined", output_filename="combined.csv"):
    os.makedirs(output_folder, exist_ok=True)
    output_path = os.path.join(output_folder, output_filename)

    header = ["Date", "Time", "BC1", "BC2", "BC3", "BC4", "BC5", "BC6", "BC7"]

    with open(output_path, 'w', newline='') as outfile:
        writer = csv.writer(outfile, delimiter=',', quoting=csv.QUOTE_MINIMAL)
        writer.writerow(header)

        for filename in os.listdir(input_folder):
            if filename.endswith(".csv"):
                input_path = os.path.join(input_folder, filename)
                print(f"Adding {filename}...")

                with open(input_path, 'r', newline='') as infile:
                    reader = csv.reader(infile, delimiter=',')
                    next(reader)  # skip header

                    for row in reader:
                        # Write each row as-is (already comma-delimited)
                        writer.writerow(row)

    print(f"Combined CSV created at: {output_path}")

if __name__ == "__main__":
    combine_csv_files()
