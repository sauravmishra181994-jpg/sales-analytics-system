Module 3 Python Programming 
A complete Python-based sales analytics system that reads transaction data, cleans and validates it, integrates product information from an external API (DummyJSON), performs various analyses , enriches the data, saves results, and generates a comprehensive text report.

# Project Overview

This project builds a full analytics pipeline for sales data with the following features:

- Read and parse sales transaction data from a pipe-delimited text file
- Clean, validate, and optionally filter transactions
- Fetch product details from DummyJSON API and create a mapping
- Enrich sales transactions with API data (category, brand, rating)
- Perform analyses:
  - Total revenue
  - Region-wise sales performance
  - Top-selling products & top customers
  - Daily sales trend & peak sales day
  - Low-performing products
- Save enriched data to a new file
- Generate a detailed formatted text report

# Features

- Encoding-safe file reading 
- Data validation & filtering 
- API integration with DummyJSON for product enrichment
- Comprehensive sales analytics & report generation
- User-friendly console interface with progress steps
- Error handling & user messages throughout

## Repository Structure
sales-analytics-system/
├── data/
│   └── sales_data.txt          # Provided sales dataset 
├── output/
│   ├── sales_report.txt        # Generated report
│   └── enriched_sales_data.txt # Enriched transactions output
├── util/
│   ├── init.py
│   ├── file_handler.py         # File reading & transaction parsing
│   ├── data_preprocessor.py    # All analysis functions 
│   ├── api_handler.py          # API fetching, mapping, enrichment
│   └── report_generator.py     # Report generation function
├── main.py                     # Main execution script
├── README.md                   
└── requirements.txt            # Project dependencies
# Requirements

Python 3.8+ (tested on 3.18)

### Install dependencies

pip install -r requirements.txt
requirements.txt contents:
textrequests>=2.28.0
numpy>=1.24.0

# How to Run

Place the dataset
Copy sales_data.txt into the data/ folder (
Run the programB main.py
The program will:
Read and parse data
Offer filtering options 
Fetch API data
Enrich transactions
Save enriched data
Generate report (output/sales_report.txt)


Check output
Enriched data: data/enriched_sales_data.txt
Report: output/sales_report.txt


Example Output 

   SALES ANALYTICS SYSTEM


[1/10] Reading sales data...
  ✓ Successfully read 96 lines

[2/10] Parsing and cleaning data...
  ✓ Parsed and cleaned 95 records

[3/10] Filter Options Available:
  Regions: North, South, East, West
  Amount Range: ₹500 - ₹90,000

Do you want to filter data? (y/n): n
  No filtering applied.

[6/10] Fetching product data from API...
  ✓ Fetched 30 products

[7/10] Enriching sales data...
  ✓ Enriched 95 transactions → 85 matched (89.5%)

[8/10] Saving enriched data...
  ✓ Done

[9/10] Generating report...
  ✓ Report saved to output/sales_report.txt

========================================
     PROCESS COMPLETE!
========================================
Troubleshooting

FileNotFoundError: Make sure data/sales_data.txt exists
API errors: Check internet connection; DummyJSON may have rate limits
Empty report: Ensure transactions and enriched_transactions have data before calling generate_sales_report
RecursionError: Make sure no circular imports exist (no file imports main.py)