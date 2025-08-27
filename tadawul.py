import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

def download_tadawul_data(date_str):
    """
    Scrapes Tadawul's daily report page and filters by date (YYYY-MM-DD).
    """
    # Convert date_str to Tadawul format (e.g., 2025/06/04)
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print(f"Invalid date: {date_str}")
        return None
    tad_date = dt.strftime("%Y/%m/%d")
    
    url = "https://www.saudiexchange.sa/Resources/Reports-v2/DetailedDaily_en.html"
    resp = requests.get(url)
    if resp.status_code != 200:
        print(f"Failed to fetch report page (HTTP {resp.status_code})")
        return None
    
    soup = BeautifulSoup(resp.text, "html.parser")
    
    # Find date text element
    if tad_date not in soup.text:
        print(f"No report found for {date_str}")
        return None
    
    # Extract first table
    table = soup.find("table")
    if table is None:
        print("No table found on page")
        return None
    
    df = pd.read_html(str(table))[0]
    print(f"Data for {date_str}:")
    print(df)
    return df

