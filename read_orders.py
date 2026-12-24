# Adds up the amounts of data/orders.csv
import csv

with open("data/orders.csv", encoding="utf-8", newline="") as file:
    orders = list(csv.DictReader(file))

total = sum(int(order["amount"]) for order in orders)
print("Orders:", len(orders))
print("Total:", total)
