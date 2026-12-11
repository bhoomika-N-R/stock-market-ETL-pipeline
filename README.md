# Stock Market Data ETL Pipeline

A modular Python-based ETL pipeline that extracts historical stock market data from the Alpha Vantage REST API, validates and transforms financial records, and loads structured data into PostgreSQL.

The project demonstrates core data engineering concepts including API integration, data quality validation, transformation logic, relational database design, and idempotent data loading.

## Overview

Financial market data is generated continuously and needs to be collected, validated, transformed, and stored before it can be used for analysis.

This project implements an end-to-end ETL workflow using Python and PostgreSQL to automate the processing of historical daily stock market data.

The pipeline currently retrieves daily IBM stock data from Alpha Vantage, applies validation rules, calculates daily percentage returns, and stores the processed records in a PostgreSQL database.

The pipeline processes API responses in memory and loads validated, transformed records directly into PostgreSQL without intermediate local file storage.

## Architecture

```text
       Alpha Vantage API
               |
               v
       Data Extraction
          extract.py
               |
               v
       Data Validation
         validate.py
               |
               v
      Data Transformation
         transform.py
               |
               v
        Data Loading
           load.py
               |
               v
          PostgreSQL
         stock_prices
```

## Key Features

### 1. API Data Extraction
- Integrates with the Alpha Vantage REST API.
- Retrieves historical daily stock market data.
- Uses environment variables to manage API credentials.
- Implements request timeout and HTTP error handling.
- Validates API responses for common error and rate-limit messages.

### 2. Data Validation
- Validates stock price records using OHLCV rules.
- Checks that high and low prices are logically consistent with open and close prices.
- Identifies valid and invalid records before processing.

### 3. Data Transformation
- Sorts stock records chronologically.
- Calculates daily percentage returns using closing prices.
- Preserves the original records while adding calculated fields.

Daily return calculation:

\[
Daily\ Return\ (\%) =
\frac{Current\ Close - Previous\ Close}{Previous\ Close}
\times 100
\]

### 4. PostgreSQL Integration
- Stores structured stock market data in PostgreSQL.
- Uses a composite primary key consisting of `symbol` and `trade_date`.
- Implements SQL UPSERT using `ON CONFLICT`.
- Prevents duplicate records and updates existing records when necessary.

### 5. Modular Architecture
The application separates extraction, validation, transformation, and loading into individual Python modules, making the pipeline easier to understand, maintain, test, and extend.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Requests | REST API integration |
| Alpha Vantage API | Historical stock market data |
| PostgreSQL | Relational data storage |
| Psycopg | Python-PostgreSQL connectivity |
| python-dotenv | Environment variable management |
| SQL | Database operations and UPSERT |

## Project Structure

```text
stock_market_pipeline/
│
├── .venv/
├── .vscode/
├── data/
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Prerequisites

Before running the project, ensure you have:

- Python 3.10 or later
- PostgreSQL
- An Alpha Vantage API key
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd stock_market_pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
ALPHA_VANTAGE_API_KEY=your_api_key

DB_HOST=localhost
DB_PORT=5432
DB_NAME=stock_market_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace the placeholder values with your own credentials.

**Security:** Never commit your `.env` file or expose API keys and database credentials in your repository.

### 5. Create the PostgreSQL database

Create a database named:

```sql
CREATE DATABASE stock_market_db;
```

Connect to the database and create the stock prices table:

```sql
CREATE TABLE stock_prices (
    symbol VARCHAR(10),
    trade_date DATE,
    open NUMERIC(12,4),
    high NUMERIC(12,4),
    low NUMERIC(12,4),
    close NUMERIC(12,4),
    volume BIGINT,
    daily_return_pct NUMERIC(12,6),
    PRIMARY KEY (symbol, trade_date)
);
```

### 6. Run the pipeline

Execute the following command from the project root:

```bash
python -m src.main
```

The pipeline will:

1. Fetch historical stock market data.
2. Extract individual stock records.
3. Validate the records.
4. Calculate daily percentage returns.
5. Load the transformed records into PostgreSQL.
6. Display processing statistics and sample transformed records.

## Database Verification

To verify the loaded records, execute:

```sql
SELECT
    symbol,
    trade_date,
    open,
    high,
    low,
    close,
    volume,
    daily_return_pct
FROM stock_prices
ORDER BY trade_date DESC
LIMIT 10;
```

To check the total number of records:

```sql
SELECT COUNT(*)
FROM stock_prices;
```

## Engineering Concepts Demonstrated

- ETL pipeline architecture
- REST API integration
- Data validation and quality checks
- Financial data transformation
- Python modular programming
- PostgreSQL schema design
- SQL transactions and UPSERT operations
- Environment variable and credential management
- Idempotent database loading using a composite primary key

## Current Scope and Future Enhancements

The current implementation focuses on a functional batch ETL workflow.

Planned enhancements include:

- Incremental data ingestion using watermark-based processing.
- Improved logging, retries, and failure recovery.
- Apache Airflow for workflow orchestration.
- Docker-based deployment.
- Automated unit and integration testing.
- Analytical queries for moving averages, returns, and trading volume.
- Interactive dashboard for stock market insights.

The current pipeline performs batch ingestion of the API response. Watermark-based incremental ingestion and automated workflow orchestration are planned enhancements.

## Author

**Bhoomika N R**

Computer Science and Engineering | Data Engineering & AI

GitHub: <https://github.com/bhoomika-N-R/stock-market-ETL-pipeline.git>

LinkedIn: <https://www.linkedin.com/in/bhoomika-n-r-551628256/>