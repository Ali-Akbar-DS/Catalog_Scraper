from urllib.parse import urljoin

def resolve_absolute_url(base_url, relative_path):
    """Safely resolves relative URLs into absolute URLs for scraping."""
    if not relative_path:
        return None
    return urljoin(base_url, relative_path)