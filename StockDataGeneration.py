import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
from alpha_vantage.timeseries import TimeSeries
from datetime import datetime, timedelta
import os
import logging
import schedule
import time

# Setup logging
logging.basicConfig(filename='data_collection.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Configuration
ALPHA_VANTAGE_API_KEY = 'YOUR_ALPHA_VANTAGE_API_KEY'  # Replace with your API key
DATA_DIR = 'financial_data'
SYMBOLS = ['AAPL', 'MSFT', '2222.SR']  # Example: Apple, Microsoft, Saudi Aramco
RISK_FREE_URLS = {
    'SAMA_repo': 'https://www.sama.gov.sa/en-US/EconomicReports/Pages/InterestRates.aspx',
    'Treasury_bill': 'https://www.treasury.gov/resource-center/data-chart-center/interest-rates/pages/TextView.aspx?data=yield'
}

# Create data directory
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def fetch_yfinance_data(symbol):
    """Fetch adjusted close price history from Yahoo Finance."""
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period='max')[['Adj Close']]
        df.reset_index(inplace=True)
        df['Symbol'] = symbol
        df.to_csv(f'{DATA_DIR}/{symbol}_yfinance.csv', index=False)
        logging.info(f'Successfully fetched Yahoo Finance data for {symbol}')
    except Exception as e:
        logging.error(f'Error fetching Yahoo Finance data for {symbol}: {e}')

def fetch_alpha_vantage_data(symbol):
    """Fetch adjusted close price history from Alpha Vantage."""
    try:
        ts = TimeSeries(key=ALPHA_VANTAGE_API_KEY, output_format='pandas')
        data, _ = ts.get_daily_adjusted(symbol, outputsize='full')
        data = data[['5. adjusted close']].rename(columns={'5. adjusted close': 'Adj Close'})
        data.reset_index(inplace=True)
        data['Symbol'] = symbol
        data.to_csv(f'{DATA_DIR}/{symbol}_alpha_vantage.csv', index=False)
        logging.info(f'Successfully fetched Alpha Vantage data for {symbol}')
    except Exception as e:
        logging.error(f'Error fetching Alpha Vantage data for {symbol}: {e}')

def scrape_tadawul_data(symbol):
    """Scrape adjusted close price history from Tadawul (simplified example)."""
    try:
        url = f'https://www.saudiexchange.sa/wps/portal/tadawul/market/market-prices?symbol={symbol}'
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Placeholder: Adjust based on actual Tadawul page structure
        table = soup.find('table', {'class': 'market-prices-table'})
        if table:
            df = pd.read_html(str(table))[0][['Date', 'Adjusted Close']]
            df['Symbol'] = symbol
            df.to_csv(f'{DATA_DIR}/{symbol}_tadawul.csv', index=False)
            logging.info(f'Successfully scraped Tadawul data for {symbol}')
        else:
            logging.warning(f'No table found for {symbol} on Tadawul')
    except Exception as e:
        logging.error(f'Error scraping Tadawul data for {symbol}: {e}')

def fetch_risk_free_rates():
    """Fetch daily/weekly risk-free rates (SAMA repo and Treasury bills)."""
    try:
        # SAMA Repo Rate (simplified scraper)
        response = requests.get(RISK_FREE_URLS['SAMA_repo'])
        soup = BeautifulSoup(response.text, 'html.parser')
        # Placeholder: Adjust based on actual SAMA page structure
        rate = soup.find('span', {'class': 'repo-rate'}).text.strip() if soup.find('span', {'class': 'repo-rate'}) else 'N/A'
        with open(f'{DATA_DIR}/sama_repo_rate.txt', 'a') as f:
            f.write(f'{datetime.now().strftime("%Y-%m-%d")},{rate}\n')
        logging.info('Successfully fetched SAMA repo rate')

        # Treasury Bill Rates
        response = requests.get(RISK_FREE_URLS['Treasury_bill'])
        df = pd.read_html(response.text)[0]
        df = df.tail(1)[['Date', '3 Mo']]  # Latest 3-month T-bill rate
        df.to_csv(f'{DATA_DIR}/treasury_bill_rates.csv', mode='a', header=False, index=False)
        logging.info('Successfully fetched Treasury bill rates')
    except Exception as e:
        logging.error(f'Error fetching risk-free rates: {e}')

def update_data():
    """Main function to update all data."""
    logging.info('Starting data update')
    for symbol in SYMBOLS:
        fetch_yfinance_data(symbol)
        fetch_alpha_vantage_data(symbol)
        if symbol.endswith('.SR'):  # Tadawul symbols
            scrape_tadawul_data(symbol)
    fetch_risk_free_rates()
    logging.info('Data update completed')

# Schedule daily updates
schedule.every().day.at("02:00").do(update_data)

if __name__ == '__main__':
    update_data()  # Run immediately on script execution
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute