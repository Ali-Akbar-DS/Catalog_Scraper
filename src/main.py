import time
from scraper.crawler import run_crawler, get_soup
from scraper.parsers import parse_product_page
from scraper.expoters import remove_duplicates, export_products_csv, export_summary_csv

def main():
    print("=== Starting Enterprise Catalog Scraper ===")
    
    # 1. Crawl the site for all product links
    product_urls = run_crawler()
    
    if not product_urls:
        print("No products found. Exiting.")
        return

    raw_products = []
    
    # 2. Visit every single detail page and extract the data
    print(f"\nScraping {len(product_urls)} product detail pages...")
    for i, url in enumerate(product_urls, 1):
        print(f"[{i}/{len(product_urls)}] Scraping: {url}")
        soup = get_soup(url)
        if soup:
            product_data = parse_product_page(soup, url)
            raw_products.append(product_data)
        time.sleep(0.5) # Polite delay to avoid crashing the server

    # 3. Clean the dataset
    print("\nCleaning data and removing duplicates...")
    clean_products, duplicates_removed = remove_duplicates(raw_products)
    print(f"Removed {duplicates_removed} duplicate products.")

    # 4. Generate the CSV Reports
    print("\nGenerating final CSV reports...")
    export_products_csv(clean_products)
    export_summary_csv(clean_products, duplicates_removed)
    
    print("\n=== Scraping Complete! Check the 'data/' folder. ===")

if __name__ == "__main__":
    main()