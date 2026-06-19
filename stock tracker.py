def stock_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "AMZN": 185,
        "MSFT": 320
    }

    portfolio = {}
    total = 0

    print("=" * 40)
    print("   Stock Portfolio Tracker")
    print("=" * 40)
    print("\nAvailable Stocks:", list(stock_prices.keys()))

    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper()

        if stock == "DONE":
            break
        if stock not in stock_prices:
            print("Stock not found! Try again.")
            continue

        qty = int(input(f"Enter quantity of {stock}: "))
        value = stock_prices[stock] * qty
        portfolio[stock] = {"qty": qty, "value": value}
        total += value
        print(f"{stock} x{qty} = ${value}")

    print("\n" + "=" * 40)
    print("       YOUR PORTFOLIO SUMMARY")
    print("=" * 40)
    for s, d in portfolio.items():
        print(f"{s}: {d['qty']} shares = ${d['value']}")
    print(f"\nTotal Investment: ${total}")

    with open("portfolio.csv", "w") as f:
        f.write("Stock,Price,Quantity,Value\n")
        for s, d in portfolio.items():
            f.write(f"{s},{stock_prices[s]},{d['qty']},{d['value']}\n")
        f.write(f"TOTAL,,,{total}\n")

    print("Results saved to portfolio.csv")

stock_tracker()
