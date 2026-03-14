import csv
import os

def remove_duplicates(products):
    """Removes duplicate products based on their URL to ensure clean data."""
    seen_urls = set()
    unique_products = []
    duplicates_removed = 0

    for product in products:
        if product['product_url'] not in seen_urls:
            seen_urls.add(product['product_url'])
            unique_products.append(product)
        else:
            duplicates_removed += 1
            
    return unique_products, duplicates_removed

def export_products_csv(products, filename="data/products.csv"):
    """Exports the complete product dataset to CSV."""
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    if not products:
        print("No products to export.")
        return

    # Extract headers from the keys of the first dictionary
    headers = list(products[0].keys())
    
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(products)
    print(f"Successfully saved {len(products)} products to {filename}")

def export_summary_csv(products, duplicates_removed, filename="data/category_summary.csv"):
    """Generates and exports the category summary report with required math."""
    summary = {}
    missing_desc_total = 0

    # Calculate metrics for each subcategory
    for p in products:
        subcat = p['subcategory']
        price = p['price']
        
        if p['description'] == "Missing":
            missing_desc_total += 1

        if subcat not in summary:
            summary[subcat] = {'count': 0, 'prices': []}
        
        summary[subcat]['count'] += 1
        summary[subcat]['prices'].append(price)

    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Write the exact headers requested by the professor
        writer.writerow(['subcategory', 'total_products', 'average_price', 'minimum_price', 'maximum_price', 'missing_descriptions', 'duplicates_removed'])
        
        for subcat, data in summary.items():
            prices = data['prices']
            avg_price = round(sum(prices) / len(prices), 2) if prices else 0.0
            min_price = min(prices) if prices else 0.0
            max_price = max(prices) if prices else 0.0
            
            writer.writerow([subcat, data['count'], avg_price, min_price, max_price, missing_desc_total, duplicates_removed])
            
    print(f"Successfully saved summary report to {filename}")