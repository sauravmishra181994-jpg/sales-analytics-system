from collections import defaultdict

def total_revenue(transactions):
    # a) calculate total revenue
    return sum(t["Quantity"] * t["UnitPrice"] for t in transactions)

def revenue_by_region(transactions):
    # b)region wise sales analysis
#Requirements:
#- Calculate total sales per region
#- Count transactions per region
#- Calculate percentage of total sales
#- Sort by total_sales in descending order
    regions = defaultdict(float)
    for t in transactions:
        regions[t["Region"]] += t["Quantity"] * t["UnitPrice"]
    return dict(sorted(regions.items(), key=lambda x: x[1], reverse=True))

def top_selling_products(transactions, n=5):
    # c)Top seling products
# Requirements:
  #- Aggregate by ProductName
# Calculate total quantity sold
#- Calculate total revenue for each product
#- Sort by TotalQuantity descending
#- Return top n products
    products = defaultdict(lambda: {"qty": 0, "revenue": 0.0})
    for t in transactions:
        name = t["ProductName"]
        products[name]["qty"] += t["Quantity"]
        products[name]["revenue"] += t["Quantity"] * t["UnitPrice"]
    sorted_products = sorted(products.items(), key=lambda x: x[1]["revenue"], reverse=True)[:n]
    return [(name, info["qty"], info["revenue"]) for name, info in sorted_products]

def daily_sales_trend(transactions):
    #d) customer purchase analysis

    
#Analyzes customer purchase patterns
#requirements:
#- Calculate total amount spent per customer
#- Count number of purchases
#- Calculate average order value
#- List unique products bought
#- Sort by total_spent descending
    daily = defaultdict(lambda: {"revenue": 0.0, "tx": 0, "customers": set()})
    for t in transactions:
        date = t["Date"]
        revenue = t["Quantity"] * t["UnitPrice"]
        daily[date]["revenue"] += revenue
        daily[date]["tx"] += 1
        daily[date]["customers"].add(t["CustomerID"])
    
    result = {}
    for date in sorted(daily.keys()):
        stats = daily[date]
        result[date] = {
            "revenue": stats["revenue"],
            "transactions": stats["tx"],
            "unique_customers": len(stats["customers"])
        }
    return result

def find_peak_sales_day(transactions):
    #Finds the date with the highest revenue.
    #Returns: tuple (date, revenue, transaction_count)
    #Example: ('2024-12-15', 185000.0, 12)
    trend = daily_sales_trend(transactions)
    if not trend:
        return None, 0.0, 0
    peak = max(trend.items(), key=lambda x: x[1]["revenue"])
    return peak[0], peak[1]["revenue"], peak[1]["transactions"]

def low_performing_products(transactions, threshold=10):
     #Identifies products with low total sales quantity.
    #Parameters:
        #transactions: list of transaction dictionaries
        #threshold: quantity threshold (default: 10)
        
    #Returns: list of tuples sorted by total quantity ascending
    stats = defaultdict(lambda: {"qty": 0, "revenue": 0.0})
    for t in transactions:
        name = t["ProductName"]
        stats[name]["qty"] += t["Quantity"]
        stats[name]["revenue"] += t["Quantity"] * t["UnitPrice"]
    
    low = [(name, s["qty"], s["revenue"]) for name, s in stats.items() if s["qty"] <= threshold]
    low.sort(key=lambda x: x[1])
    return low