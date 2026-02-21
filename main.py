import tkinter as tk
from tkinter import ttk
import yfinance as yf


def fetch_stock_data(ticker):
    try:
        stock = yf.Ticker(ticker)
        # Get current data
        data = stock.history(period='1d')
        if data.empty:
            return "No data found for this ticker."
        
        latest_price = data['Close'].iloc[-1]
        volume = data['Volume'].iloc[-1]

        return f"Ticker: {ticker.upper()}\\nPrice: ${latest_price:.2f}\\nVolume: {volume:,}"
    except Exception as e:
        return f"Error fetching data: {e}"


def analyze_stock():
    ticker_symbol = ticker_entry.get()
    if not ticker_symbol:
        result_label.config(text="Please enter a stock ticker.")
        return

    stock_info = fetch_stock_data(ticker_symbol)
    result_label.config(text=stock_info)


# --- GUI Setup ---
root = tk.Tk()
root.title("Stock Analyzer")
root.geometry("400x300")

main_frame = ttk.Frame(root, padding="10")
main_frame.pack(fill=tk.BOTH, expand=True)

# Ticker Input
ttk.Label(main_frame, text="Enter Stock Ticker:").grid(row=0, column=0, sticky=tk.W, pady=5)
ticker_entry = ttk.Entry(main_frame, width=20)
ticker_entry.grid(row=0, column=1, sticky=tk.EW, pady=5)

# Analyze Button
analyze_button = ttk.Button(main_frame, text="Analyze", command=analyze_stock)
analyze_button.grid(row=1, column=0, columnspan=2, pady=10)

# Result Display
result_label = ttk.Label(main_frame, text="", wraplength=300, justify=tk.LEFT)
result_label.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=5)

# Configure column weights to make entry expand
main_frame.columnconfigure(1, weight=1)

root.mainloop()
