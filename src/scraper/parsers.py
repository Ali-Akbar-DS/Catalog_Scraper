from bs4 import BeautifulSoup
from urllib.parse import urljoin

def clean_price(price_str):
    """Normalizes price strings (e.g., '$1,299.99') into numeric format."""
    if not price_str:
        return 0.0
    # Strip whitespace and remove the dollar sign/commas
    cleaned = price_str.replace('$', '').replace(',', '').strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0

def parse_product_page(soup, current_url, base_url="https://webscraper.io"):
    """Extracts and cleans all required fields from a product detail page."""
    
    # Initialize dictionary with safe default values in case elements are missing
    product_data = {
        'product_url': current_url,
        'category': 'Unknown',
        'subcategory': 'Unknown',
        'title': 'Missing Title',
        'price': 0.0,
        'image_url': 'No Image',
        'description': 'No description available',
        'reviews': '0'
    }

    if not soup:
        return product_data

    # 1. Extract Category and Subcategory (Usually found in breadcrumbs or sidebars)
    # The static site usually has them in <ul class="nav"> or similar, but safely extracting from breadcrumbs is best
    breadcrumbs = soup.find_all('li', class_='breadcrumb-item')
    if len(breadcrumbs) >= 3:
        product_data['category'] = breadcrumbs[1].text.strip()
        product_data['subcategory'] = breadcrumbs[2].text.strip()

    # 2. Extract Title
    title_tag = soup.find('h4', class_='title') or soup.find('h4')
    if title_tag:
        product_data['title'] = title_tag.text.strip()

    # 3. Extract and Clean Price
    price_tag = soup.find('h4', class_='price float-end pull-right') or soup.find('h4', class_='price')
    if price_tag:
        product_data['price'] = clean_price(price_tag.text)

    # 4. Extract Description safely
    desc_tag = soup.find('p', class_='description')
    if desc_tag and desc_tag.text.strip():
        product_data['description'] = desc_tag.text.strip()
    else:
        product_data['description'] = "Missing" # Flagging missing descriptions for summary report

    # 5. Extract Image URL
    img_tag = soup.find('img', class_='img-responsive')
    if img_tag and img_tag.get('src'):
        product_data['image_url'] = urljoin(base_url, img_tag.get('src'))

    # 6. Extract Reviews/Ratings
    review_tag = soup.find('p', class_='review-count pull-right float-end') or soup.find('p', class_='review-count')
    if review_tag:
        # Extract just the number (e.g., "14 reviews" -> "14")
        product_data['reviews'] = review_tag.text.replace('reviews', '').strip()

    return product_data