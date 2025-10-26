
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_STOCKS = 100  # Number of unique stocks to generate
OUTPUT_CSV = "financial_markets_data/stocks.csv"

fake = Faker()

def generate_stocks():
    """Generates a stocks dimension table."""
    print(f"Generating {NUM_STOCKS} unique stocks...")
    
    stocks_data = []
    industries = ["Technology", "Finance", "Healthcare", "Energy", "Consumer Goods", "Automotive", "Telecommunications"]
    exchanges = ["NYSE", "NASDAQ", "LSE", "TSE"]

    for i in range(NUM_STOCKS):
        ticker = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=random.randint(3, 5)))
        company_name = fake.company()
        industry = random.choice(industries)
        exchange = random.choice(exchanges)

        stocks_data.append({
            "StockID": i + 1,
            "Ticker": ticker,
            "CompanyName": company_name,
            "Industry": industry,
            "Exchange": exchange
        })

    df = pd.DataFrame(stocks_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved stocks table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_stocks()
