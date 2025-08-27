import requests

url = "https://api.twelvedata.com/stocks?exchange=XSAU&format=JSON"
r = requests.get(url)
print("Status code:", r.status_code)
data = r.json()["data"]

print(f"Found {len(data)} symbols – here are 10 samples:")
for stock in data[:10]:
    print(stock["symbol"], "-", stock["name"])
