# Tayara Real Estate Web Scraper

A Python web scraper that collects real estate property prices from Tayara.tn (a Tunisian online classifieds platform).

## Overview

This project uses Selenium to scrape property listings from Tayara's real estate section in Zaghouan, Tunisia. It automatically navigates through pages and extracts price data, saving the results to a CSV file.

## Features

- Automated pagination through Tayara listings
- Extracts property prices from real estate listings
- Saves data to CSV format with UTF-8 encoding
- Error handling for missing price data

## Prerequisites

- Python 3.x
- Google Chrome browser
- ChromeDriver (automatically managed by webdriver-manager)

## Installation

1. Create and activate a virtual environment:
```bash
python -m venv myenv
myenv\Scripts\activate
```

2. Install required dependencies:
```bash
pip install selenium pandas webdriver-manager
```

## Dependencies

- **selenium** - Web browser automation
- **pandas** - Data manipulation and CSV export
- **webdriver-manager** - Automatic ChromeDriver management

## Usage

Run the scraper:
```bash
python app.py
```

The script will:
1. Open Tayara's real estate listings page for Zaghouan
2. Extract prices from all available pages
3. Save results to `prix_immobilier_tayara.csv`

## Output

The scraper generates a CSV file (`prix_immobilier_tayara.csv`) containing:
- **Prix** (Price): The property price or "Non spécifiée" if not available

## File Structure

```
Tayara WebScraping/
├── app.py                           # Main scraper script
├── prix_immobilier_tayara.csv      # Output data file
├── myenv/                          # Virtual environment
└── README.md                       # This file
```

## Notes

- The script uses explicit waits to handle dynamic content loading
- Handles cases where price data is missing
- Automatically detects and clicks pagination buttons
- Stops gracefully when reaching the last page

## License

This project is for educational purposes only.
