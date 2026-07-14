def display_portfolio(portfolio, stock_prices):
    total_value = 0
    print("\n" + "="*65)
    print("               YOUR PERSONAL STOCK PORTFOLIO               ")
    print("="*65)
    print(f"{'Stock Symbol':<15} | {'Shares Owned':<12} | {'Current Price':<15} | {'Total Value':<12}")
    print("-" * 65)
    
    for stock, quantity in portfolio.items():
        price = stock_prices.get(stock, 0)
        stock_value = quantity * price
        total_value += stock_value
        print(f"{stock:<15} | {quantity:<12} | ${price:<14.2f} | ${stock_value:<11.2f}")
        
    print("-" * 65)
    print(f"💰 Total Portfolio Value: ${total_value:.2f}")
    print("="*65 + "\n")

my_portfolio = {
    "AAPL": 10,   
    "TSLA": 5,    
    "MSFT": 8,    
    "NVDA": 15,   
    "AMZN": 12    
}
current_prices = {
    "AAPL": 185.50,
    "TSLA": 245.20,
    "MSFT": 415.00,
    "NVDA": 128.80,
    "AMZN": 180.10
}
if __name__ == "__main__":
    display_portfolio(my_portfolio, current_prices)