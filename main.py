
import csv
import os


def clean_csv(input_file, output_file):
    try:
        with open(input_file, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print("Error: CSV file is empty or invalid.")
                return

            original_rows = 0
            cleaned_rows = []
            seen_rows = set()
            empty_rows_removed = 0
            duplicates_removed = 0

            for row in reader:
                original_rows += 1

                cleaned_row = {
                    key: value.strip() if value else ""
                    for key, value in row.items()
                }

                if not any(cleaned_row.values()):
                    empty_rows_removed += 1
                    continue

                row_key = tuple(cleaned_row.values())

                if row_key in seen_rows:
                    duplicates_removed += 1
                    continue

                seen_rows.add(row_key)
                cleaned_rows.append(cleaned_row)

            fieldnames = reader.fieldnames

        with open(output_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(cleaned_rows)

        print("\n========== CSV CLEANING REPORT ==========")
        print(f"Original rows       : {original_rows}")
        print(f"Empty rows removed  : {empty_rows_removed}")
        print(f"Duplicates removed  : {duplicates_removed}")
        print(f"Final cleaned rows  : {len(cleaned_rows)}")
        print(f"Output file         : {output_file}")
        print("=========================================")
        print("CSV cleaning completed successfully!")

    except FileNotFoundError:
        print("Error: Input CSV file not found.")
    except PermissionError:
        print("Error: Permission denied. Close the CSV file if it is open.")
    except Exception as error:
        print(f"Error: Something went wrong: {error}")


if __name__ == "__main__":
    print("===== PYTHON CSV DATA CLEANER =====")

    input_file = input("Enter CSV file name: ").strip()
    output_file = "cleaned_output.csv"

    clean_csv(input_file, output_file)
