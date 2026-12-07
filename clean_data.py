
import csv
import math


input_path = "data/retro_games.csv"
output_path = "data/retro_games.csv"

# Read and clean the CSV using only the Python standard library.
with open(input_path, "r", newline="", encoding="utf-8-sig") as source:
    reader = csv.DictReader(source)
    fieldnames = reader.fieldnames
    if not fieldnames or not {"product_name", "price", "rating"}.issubset(fieldnames):
        raise ValueError("CSV must contain product_name, price, and rating columns")
    rows = list(reader)

print("Original rows:", len(rows))

cleaned_rows = []
seen_product_names = set()
for row in rows:
    product_name = row["product_name"]
    if product_name in seen_product_names:
        continue
    seen_product_names.add(product_name)

    if product_name is None or not product_name.strip():
        continue

    try:
        price = float(row["price"])
        rating = float(row["rating"])
    except (TypeError, ValueError):
        continue

    if math.isnan(price) or math.isnan(rating):
        continue
    if price <= 0 or not 0 <= rating <= 5:
        continue

    row["price"] = str(price)
    row["rating"] = str(rating)
    cleaned_rows.append(row)

with open(output_path, "w", newline="", encoding="utf-8-sig") as destination:
    writer = csv.DictWriter(destination, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_rows)

print("Data cleaning completed!")
print("Cleaned rows:", len(cleaned_rows))
print(cleaned_rows[:5])
