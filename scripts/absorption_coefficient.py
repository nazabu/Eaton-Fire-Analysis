import os
import csv

def calculate_absorption_coefficient(input_filename,
                                     input_folder="data/combined",
                                     output_folder="data/abs_coeff"):
    # MAC values corresponding to BC1 to BC7
    MAC_values = [18.47, 14.54, 13.14, 11.58, 10.35, 7.77, 7.19]

    os.makedirs(output_folder, exist_ok=True)

    input_path = os.path.join(input_folder, input_filename)
    output_path = os.path.join(output_folder, input_filename)

    with open(input_path, 'r', newline='') as infile, \
         open(output_path, 'w', newline='') as outfile:
        
        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        # Read the header row
        header = next(reader)
        # Remove columns 3–9 (indexes 2 to 8)
        header_hidden = [col for i, col in enumerate(header) if i < 2 or i > 8]
        
        absorption_headers = [f"absorption coefficient BC{i+1}" for i in range(7)]
        writer.writerow(header_hidden + absorption_headers)

        for row_number, row in enumerate(reader, start=2):
            try:
                # Extract BC1-7 columns (indexes 2 to 8) before removing them
                bc_values = list(map(float, row[2:9]))

                # Calculate absorption coefficients
                absorption_coeffs = [bc * mac for bc, mac in zip(bc_values, MAC_values)]

                # Remove columns 3–9 from original row
                row_hidden = [val for i, val in enumerate(row) if i < 2 or i > 8]

                # Write modified row
                writer.writerow(row_hidden + [f"{val:.4f}" for val in absorption_coeffs])

            except Exception as e:
                print(f"Error processing row {row_number}: {e}")

    print(f"Processed {input_filename} -> saved in {output_folder}")

if __name__ == "__main__":
    calculate_absorption_coefficient("combined.csv")
