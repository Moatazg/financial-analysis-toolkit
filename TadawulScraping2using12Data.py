# import requests

# url = "https://www.saudiexchange.sa/tadawul.eportal.theme.helper/ThemeSearchUtilityServlet"
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
#     "Accept": "application/json, text/plain, */*",
#     "Accept-Language": "en-US,en;q=0.9",
#     "Referer": "https://www.saudiexchange.sa/",
#     "Origin": "https://www.saudiexchange.sa",
#     "Connection": "keep-alive",
# }

# r = requests.get(url, headers=headers)
# data = r.json()

# # Example: Print first 10 companies
# for entry in data[:10]:
#     print(f"{entry['symbol']:>6} | {entry['companyNameEN']}")

import requests

api_key = ""  # <- paste your API key here
symbol = "1060"        # Saudi Aramco
url = f"https://api.twelvedata.com/price?symbol={symbol}&apikey={api_key}"

response = requests.get(url)
data = response.json()

if "price" in data:
    print(f"Current price of {symbol}: {data['price']}")
else:
    print("Error:", data)

# import requests

# url = "https://api.twelvedata.com/stocks?exchange=XSAU"  # XSAU = Tadawul
# r = requests.get(url)
# print(r.status_code)
# print(r.text[:500])  # see what we got

# stocks = r.json()["data"]
# for stock in stocks[:10]:
#     print(stock["symbol"], "-", stock["name"])
