from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import time
import pandas as pd

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.maximize_window()

driver.get("https://www.forbes.com/billionaires/")

# Wait for initial table rows
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "tbody tr"))
)

billionaires = []

while True:

    # -------- Scroll to load all lazy rows --------
    for _ in range(10):
        driver.execute_script("window.scrollBy(0, 1000);")
        time.sleep(0.5)

    # -------- Re-fetch rows for THIS page --------
    rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

    for row in rows:
        cols = row.find_elements(By.TAG_NAME, "td")
        if len(cols) >= 7:
            billionaires.append({
                "Rank": cols[0].text.strip(),
                "Name": cols[1].text.strip(),
                "Networth": cols[2].text.strip(),
                "Age": cols[3].text.strip(),
                "Country": cols[4].text.strip(),
                "Source": cols[5].text.strip(),
                "Industry": cols[6].text.strip(),
            })

    # -------- Try to find NEXT button each loop --------
    try:
        next_button = driver.find_element(
            By.XPATH, '//*[@id="billionaires"]/nav/div/button[last()]'
        )
    except:
        print("No next button found.")
        break

    # If disabled → no more pages
    if not next_button.is_enabled():
        print("Reached last page.")
        break

    # Click next page
    # Scroll next button into view to avoid header overlap
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_button)
    time.sleep(0.5)

    # Now click safely
    next_button.click()

    # Wait for new rows to load
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "tbody tr"))
    )

driver.quit()

with open("Forbes_data.json", "w") as f:
    json.dump(billionaires, f, indent=4)
df = pd.DataFrame(billionaires)
df.to_csv("Forbes_data.csv")
print("Scraping complete! Saved → Forbes_data.json")

