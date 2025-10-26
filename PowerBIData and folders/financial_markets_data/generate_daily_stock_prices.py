
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_PRICE_RECORDS = 500000  # Number of daily stock price records to generate
OUTPUT_CSV = "financial_markets_data/daily_stock_prices.csv"

CALENDAR_CSV = "csv_data/calendar.csv"
STOCKS_CSV = "financial_markets_data/stocks.csv"

fake = Faker()

def generate_daily_stock_prices():
    """Generates a DataFrame of fake daily stock prices data."""
    print(f"Generating {NUM_PRICE_RECORDS} daily stock price records...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        # Ensure Date is datetime for comparison
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        stocks_df = pd.read_csv(STOCKS_CSV)
        stock_ids = stocks_df['StockID'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    price_data = []
    
    # Initialize a base price for each stock for more realistic fluctuations
    base_prices = {stock_id: random.uniform(10.0, 1000.0) for stock_id in stock_ids}

    for i in range(NUM_PRICE_RECORDS):
        price_date = random.choice(dates)
        stock_id = random.choice(stock_ids)
        
        # Simulate daily price fluctuations around a base price
        base = base_prices[stock_id]
        open_price = round(base * random.uniform(0.98, 1.02), 2)
        close_price = round(open_price * random.uniform(0.95, 1.05), 2)
        high_price = round(max(open_price, close_price) * random.uniform(1.0, 1.03), 2)
        low_price = round(min(open_price, close_price) * random.uniform(0.97, 1.0), 2)
        volume = random.randint(10000, 5000000)

        price_data.append({
            "PriceID": 700000 + i,
            "Date": price_date,
            "StockID": stock_id,
            "Open": open_price,
            "High": high_price,
            "Low": low_price,
            "Close": close_price,
            "Volume": volume
        })

    df = pd.DataFrame(price_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} daily stock prices in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_daily_stock_prices()
