# execute pip install requests on terminal first
import requests
import os
import sys

def fetch_all_products():
     #Fetches products from dummyjson.com
    #Returns: list of products (or empty list if something goes wrong)
    
    try:
        response = requests.get("https://dummyjson.com/products?limit=100", timeout=10)
        if response.status_code == 200:
            return response.json().get("products", [])
        return []
    except:
        return []

def create_product_mapping(api_products):
    #Makes a simple dictionary: product ID → useful product info
    #Input: list of products from the API
    #Output: dictionary like { 1: {'title': 'iPhone', 'category': 'phone', ...} }

    mapping = {} # empty dictionary to store results
    for p in api_products:
        pid = p.get("id")
        if isinstance(pid, int):
            mapping[pid] = {
                "title": p.get("title", ""),
                "category": p.get("category", ""),
                "brand": p.get("brand", ""),
                "price": float(p.get("price", 0)),
                "rating": float(p.get("rating", 0))
            }
    return mapping

def enrich_sales_data(transactions, product_mapping):
    enriched = []
    for t in transactions:
        new_t = t.copy()
        pid_str = t.get("ProductID", "")
        numeric_id = None
        if pid_str.startswith("P"):
            try:
                numeric_id = int(pid_str[1:])
            except ValueError:
                pass
        
        api_info = product_mapping.get(numeric_id)
        if api_info:
            new_t["API_Category"] = api_info["category"]
            new_t["API_Brand"] = api_info["brand"]
            new_t["API_Rating"] = api_info["rating"]
            new_t["API_Match"] = True
        else:
            new_t["API_Category"] = None
            new_t["API_Brand"] = None
            new_t["API_Rating"] = None
            new_t["API_Match"] = False
        enriched.append(new_t)
    return enriched

def save_enriched_data(enriched_transactions, filename="data/enriched_sales_data.txt"):
    os.makedirs(os.path.dirname(filename), exist_ok=True) #to check if foldfer exists or noty
    columns = ['TransactionID', 'Date', 'ProductID', 'ProductName', 'Quantity', 'UnitPrice', 'CustomerID', 'Region', 'API_Category', 'API_Brand', 'API_Rating', 'API_Match']
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write('|'.join(columns) + '\n') # Write header
        for t in enriched_transactions:
            row = [str(t.get(col, '')) for col in columns]  # Write each row
            f.write('|'.join(row) + '\n')
    print(f"Saved enriched data to {filename}")