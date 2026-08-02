from etl.extract import extract_posts
from etl.transform import transform_posts
from etl.load import load_incremental

def run_pipeline():
    try:
        # Extract
        df = extract_posts()

        # Transform
        df = transform_posts(df)

        # Load
        load_incremental(df)

        print("Incremental ETL completed successfully")

    except Exception as e:
        print("ETL Failed:", e)

if __name__ == "__main__":
    run_pipeline()
