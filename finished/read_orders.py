# Adds up the amounts of data/orders.csv
import csv
from pathlib import Path

with open(Path(__file__).parent / "data" / "orders.csv", encoding="utf-8", newline="") as file:
    orders = list(csv.DictReader(file))

total = sum(int(order["amount"]) for order in orders)
print("Orders:", len(orders))
print("Total:", total)
