import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

BASE_URL = "https://webscraper.io/test-sites/e-commerce/static"

def get_soup(url):
    """Safely requests a page and returns a BeautifulSoup object."""
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return BeautifulSoup(response.text, 'html.parser')
    except requests.RequestException as e:
        print(f"Error connecting to {url}: {e}")
    return None

def discover_subcategories():
    """Extracts all subcategory URLs from the sidebar navigation."""
    soup = get_soup(BASE_URL)
    subcategory_links = []
    
    if soup:
        sidebar = soup.find('ul', id='side-menu')
        if sidebar:
            for cat_tag in sidebar.find_all('a', class_='category-link'):
                cat_href = cat_tag.get('href')
                if cat_href:
                    cat_url = urljoin(BASE_URL, cat_href)
                    cat_soup = get_soup(cat_url)
                    
                    if cat_soup:
                        sub_sidebar = cat_soup.find('ul', id='side-menu')
                        if sub_sidebar:
                            for sub_tag in sub_sidebar.find_all('a', class_='subcategory-link'):
                                sub_href = sub_tag.get('href')
                                if sub_href:
                                    subcategory_links.append(urljoin(BASE_URL, sub_href))
    return list(set(subcategory_links))

def extract_product_links(subcategory_url):
    """Crawls a subcategory and maps the product links to their categories."""
    product_links = []
    current_url = subcategory_url
    
    # Extract category and subcategory directly from the URL structure
    url_parts = subcategory_url.rstrip('/').split('/')
    subcategory = url_parts[-1].capitalize() if len(url_parts) > 0 else "Unknown"
    category = url_parts[-2].capitalize() if len(url_parts) > 1 else "Unknown"
    
    while current_url:
        soup = get_soup(current_url)
        if not soup:
            break
            
        for a_tag in soup.find_all('a', class_='title'):
            link = a_tag.get('href')
            if link:
                # Save as a dictionary instead of a raw string
                product_links.append({
                    'url': urljoin(BASE_URL, link),
                    'category': category,
                    'subcategory': subcategory
                })
        
        next_page = None
        pagination = soup.find('ul', class_='pagination')
        if pagination:
            active_page = pagination.find('li', class_='active')
            if active_page:
                next_li = active_page.find_next_sibling('li')
                if next_li and next_li.find('a'):
                    next_href = next_li.find('a').get('href')
                    next_page = urljoin(BASE_URL, next_href)
        
        current_url = next_page
        time.sleep(0.5) 
        
    return product_links

def run_crawler():
    """Main crawler entry point."""
    print("Starting catalog navigation...")
    subcategories = discover_subcategories()
    print(f"Discovered {len(subcategories)} subcategories.")
    
    all_products = []
    for sub_url in subcategories:
        print(f"Crawling subcategory: {sub_url}")
        links = extract_product_links(sub_url)
        all_products.extend(links)
    
    unique_products = []
    seen = set()
    for p in all_products:
        if p['url'] not in seen:
            seen.add(p['url'])
            unique_products.append(p)
            
    print(f"Total unique products found: {len(unique_products)}")
    return unique_products