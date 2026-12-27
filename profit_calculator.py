"""USDT profit calculator.

Enter the amount invested, buy price, sell price and fees
to see USDT quantity, sale value, net profit and profit percentage.
"""


def calculate(amount, buy_price, sell_price, fees=0):
    quantity = amount / buy_price
    sale_value = quantity * sell_price
    net_profit = sale_value - amount - fees
    profit_percent = (net_profit / amount) * 100 if amount else 0
    return quantity, sale_value, net_profit, profit_percent


def main():
    amount = float(input("Amount invested (INR): "))
    buy_price = float(input("Buy price per USDT (INR): "))
    sell_price = float(input("Sell price per USDT (INR): "))
    fees = float(input("Total fees (INR, 0 if none): ") or 0)

    quantity, sale_value, net_profit, profit_percent = calculate(
        amount, buy_price, sell_price, fees
    )

    print(f"USDT quantity : {quantity:.4f}")
    print(f"Sale value    : Rs {sale_value:,.2f}")
    print(f"Net profit    : Rs {net_profit:,.2f}")
    print(f"Profit        : {profit_percent:.2f}%")


if __name__ == "__main__":
    main()
