import pandas as pd
import json


def convert_json_to_excel(json_filename, excel_filename):
    """
    Converts a JSON file to an Excel (.xlsx) file using pandas.

    Args:
        json_filename (str): The name of the input JSON file.
        excel_filename (str): The name of the output Excel file.
    """
    try:
        # Load the JSON data from the file
        with open(json_filename, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Convert the JSON data to a pandas DataFrame
        # pd.json_normalize handles nested data flattening automatically
        df = pd.json_normalize(data)

        # Export the DataFrame to an Excel file
        # index=False prevents writing the DataFrame index as a column
        df.to_excel(excel_filename, index=False, sheet_name='Data')

        print(f"Successfully converted '{json_filename}' to '{excel_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{json_filename}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


# --- Example Usage ---
# Assuming you have a 'data.json' file in the same directory.
# Example 'data.json' content (list of objects):
# [
#   {"name": "Macdara", "age": 30, "department": "HR"},
#   {"name": "Sara", "age": 25, "department": "IT"}
# ]
convert_json_to_excel('data/blockchain', 'output.xlsx')