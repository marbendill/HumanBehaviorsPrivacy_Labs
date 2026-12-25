"""Load the made-up riders: one row per person."""
import csv

with open("riders.csv") as file:
    rows = list(csv.DictReader(file))

minutes = [int(row["minutes"]) for row in rows]            # ridden last month
skipped = [row["skipped_fare"] == "yes" for row in rows]   # ever, True or False
