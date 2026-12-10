import csv
import random

random.seed(42)

products = {"Laptop": 85000, "Mouse": 1500, "Keyboard": 3500,
            "Monitor": 32000, "Headphones": 6000, "USB Cable": 500}
names = ["Ali Khan", "Sara Ahmed", "Usman Tariq", "Ayesha Noor",
         "Bilal Raza", "Hina Malik", "Zain Abbas", "Fatima Iqbal"]
cities = ["Lahore", "Karachi", "Islamabad", "Faisalabad", "Multan"]

rows = []
for i in range(1, 111):
    product = random.choice(list(products))
    date = f"2026-{random.randint(1, 11):02d}-{random.randint(1, 28):02d}"
    rows.append([1000 + i, random.choice(names), product,
                 random.randint(1, 5), products[product], date,
                 random.choice(cities)])

# Negative values
rows[5][3] = -2
rows[12][3] = -1
rows[20][4] = -500
# Missing values
rows[8][1] = ""
rows[15][1] = ""
rows[30][4] = ""
rows[40][3] = ""
rows[50][6] = ""
# Bad dates
rows[60][5] = "31-02-2026"
rows[61][5] = "not a date"
rows[62][5] = "2026/13/45"
# Extra spaces and wrong capital/small letters
rows[70][1] = "  ali khan  "
rows[71][6] = "LAHORE"
rows[72][6] = "lahore "
rows[80][2] = "laptop"
# Duplicate rows
for i in [3, 25, 45, 65, 85, 95]:
    rows.append(rows[i][:])

header = ["order_id", "customer_name", "product", "quantity",
          "price", "order_date", "city"]

with open("sales_etl_mini/data/raw/sales_raw.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

print("sales_raw.csv ban gayi!")