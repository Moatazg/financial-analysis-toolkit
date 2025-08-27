from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import time

options = Options()
options.headless = True
driver = webdriver.Firefox(options=options)

# Load the page (this executes JavaScript too)
driver.get("https://www.saudiexchange.sa/Resources/Reports-v2/DetailedDaily_en.html")

# Wait for JS to load the report
time.sleep(5)

# Extract all URLs from the page
links = [el.get_attribute("href") for el in driver.find_elements("tag name", "a")]

# Filter to get the JSON link
json_links = [link for link in links if link and "TASI_Detailed" in link and link.endswith(".json")]

driver.quit()

if json_links:
    print("Found JSON URL:", json_links[0])
else:
    print("No JSON URL found.")
