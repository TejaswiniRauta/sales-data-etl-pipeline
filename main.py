from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

def main():
    df = extract_data('data/raw_sales_data.csv')
    df_transformed = transform_data(df)
    load_data(df_transformed)
    print("ETL Process Completed.")

if __name__ == '__main__':
    main()
