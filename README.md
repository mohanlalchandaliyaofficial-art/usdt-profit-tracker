# USDT Profit Tracker

A simple Python tool to calculate profit from buying and selling USDT, including fees and profit percentage.

## What it does

- Takes the amount invested (INR), buy price, sell price and total fees
- Calculates how much USDT you receive
- Calculates the sale value and net profit
- Shows profit percentage on the amount invested

## Formula

USDT quantity = amount invested / buy price
Sale value = USDT quantity x sell price
Net profit = sale value - amount invested - fees
Profit % = net profit / amount invested x 100

## Usage

Run: python profit_calculator.py

Then enter the amount, buy price, sell price and fees when asked.

## Example

Investing Rs 3,000 at a buy price of Rs 103.5 and selling at Rs 111 gives about 28.99 USDT, a sale value of about Rs 3,217 and a gross profit of about Rs 217 before fees.
