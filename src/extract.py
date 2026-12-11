import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

if not API_KEY:
    raise ValueError("ALPHA_VANTAGE_API_KEY is missing.")


def fetch_stock_data():

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": "IBM",
        "outputsize": "compact",
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    if "Error Message" in data:
        raise ValueError(data["Error Message"])

    if "Note" in data or "Information" in data:
        raise ValueError("Alpha Vantage API limit or information message received.")

    if "Time Series (Daily)" not in data:
        raise ValueError("Unexpected API response format.")

    return data


def extract_stock_records(data):

    symbol = data["Meta Data"]["2. Symbol"]
    time_series = data["Time Series (Daily)"]

    records = []

    for date, values in time_series.items():

        record = {
            "date": date,
            "symbol": symbol,
            "open": float(values["1. open"]),
            "high": float(values["2. high"]),
            "low": float(values["3. low"]),
            "close": float(values["4. close"]),
            "volume": int(values["5. volume"])
        }

        records.append(record)

    return records


if __name__ == "__main__":

    stock_data = fetch_stock_data()

    records = extract_stock_records(stock_data)

    print("Total records:", len(records))
    print("\nFirst three records:")

    for record in records[:3]:
        print(record)
