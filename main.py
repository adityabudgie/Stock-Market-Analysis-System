import os

import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf


OUTPUT_FOLDER = "output"
CSV_FILE = os.path.join(OUTPUT_FOLDER, "stock_data.csv")
CHART_FILE = os.path.join(OUTPUT_FOLDER, "stock_chart.png")


def create_output_folder():
    """Create the output folder if it does not already exist."""
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)


def get_user_input():
    """Ask the user for stock ticker and date range."""
    print("\nStock Market Analysis System")
    print("--------------------------------")
    print("Example tickers: AAPL, MSFT, TSLA, INFY.NS, TCS.NS")

    ticker = input("Enter stock ticker symbol: ").strip().upper()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()

    return ticker, start_date, end_date


def download_stock_data(ticker, start_date, end_date):
    """Download historical stock data using yfinance."""
    try:
        stock_data = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            progress=False,
            auto_adjust=False,
        )

        if stock_data.empty:
            print("\nNo data found. Please check the ticker symbol or date range.")
            return None

        return stock_data

    except Exception as error:
        print(f"\nSomething went wrong while downloading data: {error}")
        return None


def clean_stock_data(stock_data):
    """Prepare stock data for analysis."""
    stock_data = stock_data.copy()

    # yfinance sometimes returns multi-level column names. This keeps names simple.
    if isinstance(stock_data.columns, pd.MultiIndex):
        stock_data.columns = stock_data.columns.get_level_values(0)

    stock_data.dropna(inplace=True)

    return stock_data


def calculate_daily_returns(stock_data):
    """Calculate percentage change in closing price from one day to the next."""
    stock_data["Daily Return"] = stock_data["Close"].pct_change() * 100
    return stock_data


def calculate_moving_averages(stock_data):
    """Calculate 20-day and 50-day moving averages."""
    stock_data["20-Day MA"] = stock_data["Close"].rolling(window=20).mean()
    stock_data["50-Day MA"] = stock_data["Close"].rolling(window=50).mean()
    return stock_data


def display_summary(stock_data, ticker):
    """Display useful summary statistics."""
    highest_price = stock_data["High"].max()
    lowest_price = stock_data["Low"].min()
    average_close = stock_data["Close"].mean()
    total_volume = stock_data["Volume"].sum()

    print(f"\nStock Analysis for {ticker}")
    print("--------------------------------")
    print(f"Highest Price: {highest_price:.2f}")
    print(f"Lowest Price: {lowest_price:.2f}")
    print(f"Average Closing Price: {average_close:.2f}")
    print(f"Total Trading Volume: {int(total_volume):,}")


def display_daily_returns(stock_data):
    """Display the latest daily returns."""
    print("\nLatest Daily Returns")
    print("--------------------------------")

    daily_returns = stock_data[["Close", "Daily Return"]].dropna().tail(10)

    if daily_returns.empty:
        print("Not enough data to calculate daily returns.")
    else:
        print(daily_returns.round(2))


def save_data_to_csv(stock_data):
    """Save downloaded and calculated stock data to a CSV file."""
    stock_data.to_csv(CSV_FILE)
    print(f"\nData saved successfully: {CSV_FILE}")


def plot_stock_chart(stock_data, ticker):
    """Plot closing price and moving averages."""
    plt.figure(figsize=(12, 6))

    plt.plot(stock_data.index, stock_data["Close"], label="Closing Price")
    plt.plot(stock_data.index, stock_data["20-Day MA"], label="20-Day Moving Average")
    plt.plot(stock_data.index, stock_data["50-Day MA"], label="50-Day Moving Average")

    plt.title(f"{ticker} Stock Price Analysis")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(CHART_FILE)
    print(f"Chart saved successfully: {CHART_FILE}")

    plt.show()


def run_analysis():
    """Run the complete stock analysis workflow."""
    create_output_folder()

    ticker, start_date, end_date = get_user_input()

    if not ticker or not start_date or not end_date:
        print("\nAll fields are required. Please run the program again.")
        return

    stock_data = download_stock_data(ticker, start_date, end_date)

    if stock_data is None:
        return

    stock_data = clean_stock_data(stock_data)
    stock_data = calculate_daily_returns(stock_data)
    stock_data = calculate_moving_averages(stock_data)

    display_summary(stock_data, ticker)
    display_daily_returns(stock_data)
    save_data_to_csv(stock_data)
    plot_stock_chart(stock_data, ticker)

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    run_analysis()
