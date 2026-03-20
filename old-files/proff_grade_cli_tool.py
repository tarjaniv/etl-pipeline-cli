import csv

def read_from_csv(filename):
    data = []

    with open (filename, "r") as file:
        reader = csv.DictReader(file)
        for row in  reader:
            data.append(row)

    return data

def transform(data):
    new_data = []
    for row  in data:
        salary = float(row["salary"])

        new_row = {
            "name": row["name"],
            "salary": salary,
            "tax": salary * 0.1
        }

        new_data.append(new_row)

    return new_data

def write_to_csv(data, filename):
    if not data:
        print("No data to write.")
        return

    keys = data[0].keys()

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

import sys

import argparse


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Simple ETL Pipeline")

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path to output CSV file"
    )

    args = parser.parse_args()

    extracted_data = read_from_csv(args.input)
    transformed_data = transform(extracted_data)
    write_to_csv(transformed_data, args.output)

    print("ETL pipeline completed successfully!")