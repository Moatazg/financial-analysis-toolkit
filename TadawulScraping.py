import os
import requests
import pandas as pd
from datetime import datetime

def download_tadawul_data(date_str, save_dir="tadawul_data"):
    """
    Downloads daily Tadawul stock data for a given date (format: 'YYYY-MM-DD')
    """
    # Ensure directory exists
    os.makedirs(save_dir, exist_ok=True)
    
    # Tadawul might format the URL using day/month/year in Arabic calendar
    # For now, assume English version with fixed pattern (we'll inspect this manually)
    
    # Example of a typical link format — adjust based on actual pattern:
    url = "https://www.saudiexchange.sa/Resources/Reports-v2/DetailedDaily_en.html"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            filepath = os.path.join(save_dir, f"tadawul_{date_str}.xls")
            with open(filepath, "wb") as f:
                f.write(response.content)
            print(f"Downloaded: {filepath}")
            # Preview data
            df = pd.read_excel(filepath)
            print(df.head())
            return df
        else:
            print(f"Data not available for {date_str} (status code: {response.status_code})")
            return None
    except Exception as e:
        print(f"Error downloading {date_str}: {e}")
        return None

# Example usage
download_tadawul_data("2025-04-30")
