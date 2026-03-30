products = {
    "Laptop": 80000,
    "Mobile": 30000,
    "Tablet": 25000
}

expensive = max(products, key=products.get)

print("Most expensive product:", expensive)
print("Price:", products[expensive])