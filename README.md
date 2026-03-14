# Catalog Scraper Mini Project

## Project Purpose
This project is an automated ETL (Extract, Transform, Load) pipeline designed to scrape a static e-commerce catalog. [cite_start]It discovers the site structure, handles pagination, extracts detailed product data, and exports clean, deduplicated datasets for analysis [cite: 171-173].

## Setup and Dependencies (uv)
[cite_start]This project is managed exclusively with `uv` [cite: 46-47].
1. [cite_start]Initialize the project: `python -m uv init` [cite: 49]
2. [cite_start]Install dependencies: `python -m uv add requests beautifulsoup4` [cite: 50]
3. [cite_start]Managed via: `pyproject.toml` [cite: 51]

## How to Run the Scraper
[cite_start]To execute the full pipeline and generate the CSV files, run[cite: 52]:
`python -m uv run src/main.py`

## Git Branch Workflow Followed
[cite_start]We followed a professional feature-branching workflow [cite: 31-44]:
* [cite_start]**main**: Production-ready code[cite: 32].
* [cite_start]**dev**: Primary integration branch[cite: 33].
* [cite_start]**feature/catalog-navigation**: Discovery and pagination logic[cite: 38].
* [cite_start]**feature/product-details**: Data extraction and parsing[cite: 39].
* [cite_start]**fix/deduplication**: Logic to remove duplicate records[cite: 42].
* [cite_start]**fix/url-resolution**: Safe URL joining and main engine logic[cite: 41].

## Assumptions & Limitations
* [cite_start]**Assumptions**: The site structure remains static and uses standard Bootstrap 3 classes for navigation[cite: 126].
* [cite_start]**Limitations**: The scraper cannot render JavaScript (Selenium/Playwright were prohibited per rubric) [cite: 27-28, 127].

## Final Outputs
[cite_start]Generated files are stored in the `data/` directory[cite: 112]:
1. [cite_start]`products.csv`: Full product dataset[cite: 79].
2. [cite_start]`category_summary.csv`: Aggregated report by subcategory[cite: 80].