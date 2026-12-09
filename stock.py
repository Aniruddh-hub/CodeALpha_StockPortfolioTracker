
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker")

while True:

    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be positive.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    investment = stock_prices[stock] * quantity

    total_investment += investment

    print("Investment value:", investment)

print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity

    print(stock, "Quantity:", quantity, "Value:", value)

print("Total Investment:", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock} Quantity: {quantity} Value: {value}\n")

    file.write(f"Total Investment: {total_investment}")

print("Portfolio saved successfully!")
