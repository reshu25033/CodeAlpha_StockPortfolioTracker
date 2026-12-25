
import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 175
}

my_stocks = []
total = 0

print("Welcome to Stock Portfolio Tracker")

print("\nAvailable stocks:")
for stock in stock_prices:
    print(stock, "- $", stock_prices[stock])

while True:
    name = input("\nEnter stock name (or done): ").strip().upper()

    if name == "DONE":
        break

    if name in stock_prices:
        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Please enter a valid quantity.")
                continue

            price = stock_prices[name]
            amount = price * quantity

            total = total + amount

            my_stocks.append([name, quantity, price, amount])

            print("Stock added successfully!")
            print("Investment amount: $", amount)

        except ValueError:
            print("Please enter a valid number.")

    else:
        print("Stock not available.")

print("\n------ My Portfolio ------")

for stock in my_stocks:
    print(stock[0], "| Quantity:", stock[1],
          "| Price:", stock[2], "| Total:", stock[3])

print("\nTotal Investment: $", total)

with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Investment"])
    writer.writerows(my_stocks)
    writer.writerow(["Total", "", "", total])

print("\nPortfolio saved successfully!")
