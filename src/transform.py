def transform_stock_records(records):
    sorted_records = sorted(records, key=lambda record: record["date"])
    previous_close = None
    transformed_records = []

    for record in sorted_records:
        current_close = record["close"]

        if previous_close is None:
            daily_return = None
        else:
            daily_return = ((current_close - previous_close) / previous_close) * 100

        previous_close = current_close

        transformed_record = record.copy()
        transformed_record["daily_return_pct"] = daily_return

        transformed_records.append(transformed_record)
    

    return transformed_records

if __name__ == "__main__":
    # sample_records = [
    #     {"date": "2026-11-27", "close": 105},
    #     {"date": "2026-11-24", "close": 100},
    #     {"date": "2026-11-25", "close": 110}
    # ]
    sample_records = [
    {
        "date": "2026-11-27",
        "symbol": "IBM",
        "open": 102,
        "high": 108,
        "low": 101,
        "close": 105,
        "volume": 3000000
    },
    {
        "date": "2026-11-24",
        "symbol": "IBM",
        "open": 98,
        "high": 103,
        "low": 97,
        "close": 100,
        "volume": 2500000
    },
    {
        "date": "2026-11-25",
        "symbol": "IBM",
        "open": 105,
        "high": 112,
        "low": 104,
        "close": 110,
        "volume": 3500000
    }
]

    result = transform_stock_records(sample_records)

    for record in result:
        print(record)

