# CodeAlpha Task 2
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMAZON": 130,
    "MSFT": 300
}

portfolio = {}

total = 0


print("===== STOCK PORTFOLIO TRACKER =====")

count = int(input("How many stocks you have: "))


for i in range(count):

    stock = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))


    if stock in stock_prices:

        amount = stock_prices[stock] * quantity

        portfolio[stock] = amount

        total += amount

        print("Investment value:", amount)

    else:

        print("Stock not found")


print("\n----- Portfolio Summary -----")


for stock, amount in portfolio.items():

    print(stock, ":", amount)


print("Total Investment Value:", total)



# File handling

with open("portfolio_report.txt", "w") as file:

    file.write("Stock Portfolio Report\n\n")

    for stock, amount in portfolio.items():

        file.write(stock + " : " + str(amount) + "\n")


    file.write("\nTotal Value: " + str(total))


print("\nFile saved successfully")