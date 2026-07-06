# Stock Market Analysis System

A beginner-friendly Python project that downloads historical stock market data, calculates simple stock statistics, and creates a chart with moving averages.

This project is designed for a second-year engineering student's resume and can be understood quickly before an interview. It uses only Python, Pandas, Matplotlib, and yfinance.

## Features

- Accepts any stock ticker symbol from the user
- Downloads historical stock data using yfinance
- Displays highest price, lowest price, average closing price, and total trading volume
- Calculates daily returns
- Calculates 20-day and 50-day moving averages
- Plots closing price with moving averages
- Saves stock data to a CSV file
- Saves the stock chart as a PNG image
- Handles invalid ticker symbols or empty data gracefully

## Technologies Used

- Python
- Pandas
- Matplotlib
- yfinance

## Folder Structure

```text
Stock-Market-Analysis-System/
|-- main.py
|-- requirements.txt
|-- README.md
|-- output/
    |-- stock_data.csv
    |-- stock_chart.png
```

## Installation

1. Open the project folder in VS Code.
2. Open the terminal in VS Code.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the project from the terminal:

```bash
python main.py
```

Then enter the ticker symbol and date range when asked.

Example:

```text
Enter stock ticker symbol: AAPL
Enter start date (YYYY-MM-DD): 2023-01-01
Enter end date (YYYY-MM-DD): 2024-01-01
```

For Indian stocks, use the `.NS` suffix.

Example:

```text
Enter stock ticker symbol: TCS.NS
```

## Sample Output

```text
Stock Analysis for AAPL
--------------------------------
Highest Price: 199.62
Lowest Price: 124.17
Average Closing Price: 172.55
Total Trading Volume: 14,852,398,700
```

## Sample Output Screenshots

### Terminal Output

Placeholder for terminal output screenshot.

### Stock Chart

Placeholder for stock chart screenshot.

The generated chart will be saved at:

```text
output/stock_chart.png
```

The downloaded stock data will be saved at:

```text
output/stock_data.csv
```

## Interview Explanation

This project follows a simple workflow:

1. Take ticker symbol and date range from the user.
2. Download historical stock data using yfinance.
3. Clean the data and remove missing values.
4. Calculate daily returns and moving averages.
5. Display summary statistics.
6. Save the data as a CSV file.
7. Plot and save the stock chart.

The project does not use machine learning or prediction. It focuses on basic data analysis and visualization, which makes it easy to explain in interviews.
