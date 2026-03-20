import argparse
from etl_tool.pipeline import run_pipeline

def main():
    parser = argparse.ArgumentParser(description="simple etl pipeline")

    parser.add_argument("--input", required=True)
    parser.add_argument("--output",required=True)

    args = parser.parse_args()

    run_pipeline(args.input, args.output)

    print("etl pipeline run successfully")

if __name__ ==  "__main__":
    main()