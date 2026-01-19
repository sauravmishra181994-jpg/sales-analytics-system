# task 41. Report generation
import os
from datetime import datetime
from collections import defaultdict

def generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt"):
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    if not transactions:
        with open(output_file, "w") as f:
            f.write("No data available.\n")
        return

    total_tx = len(transactions)
    total_revenue = sum(t["Quantity"] * t["UnitPrice"] for t in transactions)
    avg_order = total_revenue / total_tx if total_tx > 0 else 0

    dates = [t["Date"] for t in transactions]
    min_date = min(dates)
    max_date = max(dates)

    # Region stats
    region_stats = defaultdict(lambda: {"revenue": 0.0, "count": 0})
    for t in transactions:
        region = t["Region"]
        revenue = t["Quantity"] * t["UnitPrice"]
        region_stats[region]["revenue"] += revenue
        region_stats[region]["count"] += 1

    sorted_regions = sorted(region_stats.items(), key=lambda x: x[1]["revenue"], reverse=True)

    # Top products
    product_stats = defaultdict(lambda: {"qty": 0, "revenue": 0.0})
    for t in transactions:
        name = t["ProductName"]
        product_stats[name]["qty"] += t["Quantity"]
        product_stats[name]["revenue"] += t["Quantity"] * t["UnitPrice"]

    top_products = sorted(product_stats.items(), key=lambda x: x[1]["revenue"], reverse=True)[:5]

    # Top customers
    customer_stats = defaultdict(lambda: {"spent": 0.0, "orders": 0})
    for t in transactions:
        cid = t["CustomerID"]
        customer_stats[cid]["spent"] += t["Quantity"] * t["UnitPrice"]
        customer_stats[cid]["orders"] += 1

    top_customers = sorted(customer_stats.items(), key=lambda x: x[1]["spent"], reverse=True)[:5]

    # Daily trend
    daily = defaultdict(lambda: {"revenue": 0.0, "tx": 0, "customers": set()})
    for t in transactions:
        date = t["Date"]
        daily[date]["revenue"] += t["Quantity"] * t["UnitPrice"]
        daily[date]["tx"] += 1
        daily[date]["customers"].add(t["CustomerID"])

    sorted_daily = sorted(daily.items(), key=lambda x: x[0])

    # API enrichment
    enriched_count = sum(1 for t in enriched_transactions if t.get("API_Match", False))
    success_rate = (enriched_count / len(enriched_transactions) * 100) if enriched_transactions else 0
    failed = set(t["ProductName"] for t in enriched_transactions if not t.get("API_Match", False))

    # Write report
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=======================================\n")
        f.write("     SALES ANALYTICS REPORT\n")
        f.write("=======================================\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Records Processed: {total_tx:,}\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write("-" * 40 + "\n")
        f.write(f"Total Revenue:      ₹{total_revenue:,.2f}\n")
        f.write(f"Total Transactions: {total_tx:,}\n")
        f.write(f"Average Order Value:₹{avg_order:,.2f}\n")
        f.write(f"Date Range:         {min_date} to {max_date}\n\n")

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("-" * 40 + "\n")
        f.write(f"{'Region':<12} {'Sales':>12} {'% Total':>10} {'Tx':>6}\n")
        f.write("-" * 40 + "\n")
        for reg, info in sorted_regions:
            pct = info["revenue"] / total_revenue * 100 if total_revenue > 0 else 0
            f.write(f"{reg:<12} {info['revenue']:>12,.0f} {pct:>9.1f}% {info['count']:>6}\n")
        f.write("\n")

        f.write("TOP 5 PRODUCTS\n")
        f.write("-" * 40 + "\n")
        for i, (name, info) in enumerate(top_products, 1):
            f.write(f"{i}. {name[:30]:30} Qty:{info['qty']:4} ₹{info['revenue']:,.0f}\n")
        f.write("\n")

        f.write("TOP 5 CUSTOMERS\n")
        f.write("-" * 40 + "\n")
        for i, (cid, info) in enumerate(top_customers, 1):
            f.write(f"{i}. {cid:12} ₹{info['spent']:,.0f} ({info['orders']} orders)\n")
        f.write("\n")

        f.write("DAILY SALES TREND (sample)\n")
        f.write("-" * 40 + "\n")
        for date, stats in sorted_daily[:8]:
            f.write(f"{date} ₹{stats['revenue']:,.0f} {stats['tx']} tx {len(stats['customers'])} cust\n")
        if len(sorted_daily) > 8:
            f.write("... more days\n")
        f.write("\n")

        f.write("API ENRICHMENT SUMMARY\n")
        f.write("-" * 40 + "\n")
        f.write(f"Enriched: {enriched_count} / {len(enriched_transactions)} ({success_rate:.1f}%)\n")
        if failed:
            f.write("Failed:\n")
            for p in sorted(failed):
                f.write(f" - {p}\n")
        else:
            f.write("All matched!\n")
        f.write("\n")

        f.write("=======================================\n")
        f.write("Report complete\n")

    print(f"Report saved: {output_file}")