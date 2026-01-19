import os

def read_sales_data(filename="data/sales_data.txt"):
    
    #Reads sales data handling encoding issues.
    #Returns list of raw lines (strings) - no header, no empty lines
    
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as f:
                lines = [line.strip() for line in f if line.strip()]
                if lines and 'TransactionID' in lines[0]:
                    return lines[1:]  # this wil skip header
                return lines
        except UnicodeDecodeError:
            continue#to try next encoding
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {filename}")
        except Exception as e:
            raise Exception(f"Error reading {filename} with {encoding}: {e}")
    
    #raise UnicodeDecodeError("Failed to decode file with any encoding")


def parse_transactions(raw_lines):
    
    #Parses raw lines into list of dictionaries.
    #Handles pipe delimiter and commas in fields.
    
    transactions = []
    
    for line in raw_lines:
        fields = line.split('|')
        if len(fields) != 8:
            continue  # this s to skip invalid rows
        
        transaction_id, date, product_id, product_name, qty_str, price_str, cust_id, region = fields
        
        try:
            quantity = int(qty_str.replace(',', ''))
            unit_price = float(price_str.replace(',', ''))
        except ValueError:
            continue
        
        transactions.append({
            'TransactionID': transaction_id.strip(),
            'Date': date.strip(),
            'ProductID': product_id.strip(),
            'ProductName': product_name.strip(),
            'Quantity': quantity,
            'UnitPrice': unit_price,
            'CustomerID': cust_id.strip(),
            'Region': region.strip()
        })
    
    return transactions


def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    
    #- Checks if transactions look correct
    #- Removes bad ones
    #- Can filter by region or total amount
    # Returns: good transactions + how many were removed + short summary
    
    valid = []
    invalid_count = 0
    
    for t in transactions:
        # To perform basic validation
        if (not t["TransactionID"].startswith('T') or
            not t["ProductID"].startswith('P') or
            not t["CustomerID"].startswith('C') or
            t["Quantity"] < 0 or
            t["UnitPrice"] < 0):
            invalid_count += 1
            continue
        
        amount = t["Quantity"] * t["UnitPrice"]
        
        # Filters
        if region is not None and t["Region"] != region:
            continue
        if min_amount is not None and amount < min_amount:
            continue
        if max_amount is not None and amount > max_amount:
            continue
        
        valid.append(t)
    
    summary = {
        "total_input": len(transactions),
        "valid": len(valid),
        "invalid": invalid_count,
        "filtered_region": 0,  
        "filtered_amount": 0
    }
    
    return valid, invalid_count, summary