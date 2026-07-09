import os
import pandas as pd

# Define the root directory where your subfolders are located
# Use "." for the current directory where the script is running
root_directory = "."
output_filename = "weather_data.csv"

# List to hold dataframes from each CSV file
all_dataframes = []

# Walk through all directories and subfolders
for root, dirs, files in os.walk(root_directory):
    # Only process if the current folder is named 'raw data'
    if os.path.basename(root) == "rawdata":
        for file in files:
            # Check if the file is a CSV
            if file.endswith(".csv"):
                file_path = os.path.join(root, file)
                print(f"Processing: {file_path}")

                # Read CSV: skip first 3 rows, 4th row (index 3) becomes header
                df = pd.read_csv(file_path, skiprows=3)

                # Append to our list
                all_dataframes.append(df)

# Concatenate all dataframes if any were found
if all_dataframes:
    combined_df = pd.concat(all_dataframes, ignore_index=True)

    # Save the combined data to a single CSV file
    combined_df.to_csv(output_filename, index=False)
    print(f"Success! Combined data saved to '{output_filename}'")
else:
    print("No CSV files found in 'raw data' subfolders.")
