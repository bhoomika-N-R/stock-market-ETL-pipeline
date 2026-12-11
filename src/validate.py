def validate_stock_records(records):

    valid_records = []
    invalid_records = []

    for record in records:

        high = record["high"]
        low = record["low"]
        open_price = record["open"]
        close = record["close"]
        volume = record["volume"]

        if high >= low and high >= open_price and high >= close and high > 0 and low > 0 and open_price > 0 and close > 0 and low <= open_price and low <= close and volume > 0:
            valid_records.append(record)
        else:
            invalid_records.append(record)

    return valid_records, invalid_records