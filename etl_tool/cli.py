import argparse
from etl_tool.pipeline import read_from_csv, transform, write_to_csv

def main():
    parser = argparse.ArgumentParser(description="simple etl pipelines")

    parser.add_argument("--input", required=True, help="Input CSV File.")
    parser.add_argument("--output", required=True, help="Output CSV File.")

    args = parser.parse_args()

    print(f"[INFO Reading file: {args.input}]")
    extracted_data = read_from_csv(args.input)

    print(f"[INFO] {len(extracted_data)} records extracted")

    print(f"[INFO] Transforming data")
    transformed_data = transform(extracted_data)

    print(f"[INFO] writting output file")
    write_to_csv(transformed_data, args.output)

    print("[SUCCESS]ETL pipeline completed successfully.")

if __name__ == "__main__":
    main()