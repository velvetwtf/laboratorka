products = {
    "ноутбук": {"price": 50000, "sold": 15},
    "мышь": {"price": 1000, "sold": 45},
    "клавиатура": {"price": 2500, "sold": 30},
    "монитор": {"price": 30000, "sold": 8}
}

most_sold_name = ""
max_sold = 0

total_revenue = 0

best_revenue_name = ""
max_revenue = 0

for name, info in products.items():
    if info["sold"] > max_sold:
        max_sold = info["sold"]
        most_sold_name = name
        
    item_revenue = info["price"] * info["sold"]
    total_revenue += item_revenue
    
    if item_revenue > max_revenue:
        max_revenue = item_revenue
        best_revenue_name = name

print(f"самый продаваемый товар: {most_sold_name}")
print(f"общая выручка магазина: {total_revenue}")
print(f"товар с наибольшей выручкой: {best_revenue_name}")
