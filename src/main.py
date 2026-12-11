from src.extract import fetch_stock_data, extract_stock_records
from src.validate import validate_stock_records
from src.transform import transform_stock_records
from src.load import load_stock_records


def main():

    stock_data = fetch_stock_data()
    records = extract_stock_records(stock_data)

    valid_records, invalid_records = validate_stock_records(records)

    transformed_records = transform_stock_records(valid_records)

    print("Total records:", len(records))
    print("Valid records:", len(valid_records))
    print("Invalid records:", len(invalid_records))
    print("Transformed records:", len(transformed_records))

    print("\nFirst three transformed records:")
    for record in transformed_records[:3]:
        print(record)

    if transformed_records:
        load_stock_records(transformed_records)
    else:
        print("No valid records to load.")


if __name__ == "__main__":
    main()
