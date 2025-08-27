# import requests

# url = "https://www.saudiexchange.sa/tadawul.eportal.theme.helper/ThemeSearchUtilityServlet"
# headers = {"User-Agent": "Mozilla/5.0"}  # Required to avoid blocking

# r = requests.get(url, headers=headers)

# print("Status code:", r.status_code)
# print("Content length:", len(r.text))
# print("Preview:", r.text[:300])

import requests

url = "https://www.saudiexchange.sa/tadawul.eportal.theme.helper/ThemeSearchUtilityServlet"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 " +
                  "(KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.saudiexchange.sa/",
    "X-Requested-With": "XMLHttpRequest",
}

r = requests.get(url, headers=headers)
print("Status code:", r.status_code)
print("Preview:", r.text[:500])
