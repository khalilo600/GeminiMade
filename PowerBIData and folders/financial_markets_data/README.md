# Financial Markets Data (Stock Prices)

This folder contains data related to financial markets, specifically daily stock prices.

## Files:

### `stocks.csv`
*   **Description:** A dimension table listing various stock instruments.
*   **Columns:**
    *   `StockID`: Unique identifier for a stock (Primary Key)
    *   `Ticker`: Stock ticker symbol
    *   `CompanyName`: Name of the company
    *   `Industry`: Industry sector of the company
    *   `Exchange`: Stock exchange where the stock is traded

### `daily_stock_prices.csv`
*   **Description:** A fact table tracking daily stock price movements.
*   **Columns:**
    *   `PriceID`: Unique identifier for a price record (Primary Key)
    *   `Date`: Date of the price record (Foreign Key linking to `csv_data/calendar.csv`'s `Date`)
    *   `StockID`: Foreign Key linking to `stocks.csv`
    *   `Open`: Opening price of the stock for the day
    *   `High`: Highest price of the stock for the day
    *   `Low`: Lowest price of the stock for the day
    *   `Close`: Closing price of the stock for the day
    *   `Volume`: Trading volume for the day
