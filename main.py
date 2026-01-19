from Utils.file_handler import read_sales_data, parse_transactions, validate_and_filter
from Utils.data_preprocessor import total_revenue, revenue_by_region, top_selling_products, daily_sales_trend, find_peak_sales_day, low_performing_products
from Utils.report_generator import generate_sales_report
from Utils.api_handler import fetch_all_products, create_product_mapping, enrich_sales_data, save_enriched_data

def main():
    print("=" * 40)
    print("   SALES ANALYTICS SYSTEM")
    print("=" * 40)
    print()

    try:
        print("[1/10] Reading sales data...")
        raw_lines = read_sales_data("data/sales_data.txt")
        print(f"  ✓ Read {len(raw_lines)} lines")

        print("[2/10] Parsing and cleaning...")
        transactions = parse_transactions(raw_lines)
        print(f"  ✓ Parsed {len(transactions)} records")

        if not transactions:
            print("No data. Exiting.")
            return

        # Filter (optional)
        print("[3/10] Filter options...")
        filter_choice = input("Filter? (y/n): ").lower()
        if filter_choice == 'y':
            pass
        else:
            analysis_data=filtered = transactions

        analysis_data = filtered=transactions

        print("[6/10] Fetching API products...")
        api_products = fetch_all_products()
        product_mapping = create_product_mapping(api_products) if api_products else {}

        print("[7/10] Enriching...")
        enriched = enrich_sales_data(analysis_data, product_mapping)

        print("[8/10] Saving enriched...")
        save_enriched_data(enriched)

        print("[9/10] Generating report...")
        generate_sales_report(analysis_data, enriched)
        print("  ✓ Done")

        print("=" * 40)
        print("     PROCESS COMPLETE!")
        print("=" * 40)

    except Exception as e:
        print("!" * 50)
        print("ERROR:", type(e).__name__, str(e))
        print("!" * 50)

if __name__ == "__main__":
    main()