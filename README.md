# Forbes-2025---Billionaires
A Selenium-based automated scraper that extracts Forbes billionaire data across all paginated sections. Collects rank, name, net worth, age, country, source, and industry into JSON and CSV formats.

A Python Selenium automation script that scrapes billionaire data from the Forbes website across all pages. It scrolls dynamically, handles pagination, and exports the collected dataset into JSON and CSV formats.

---

## 🚀 Features
- Automated browsing using Selenium WebDriver  
- Dynamic scrolling to load lazy-loaded table rows  
- Automatic pagination handling  
- Extracts: Rank, Name, Net Worth, Age, Country, Source, Industry  
- Outputs data to `Forbes_data.json` and `Forbes_data.csv`

---

## 🛠 Requirements

Install dependencies:

```
pip install selenium pandas
Download ChromeDriver compatible with your Chrome version:
👉 https://googlechromelabs.github.io/chrome-for-testing/
```
## 📂 Project Structure
```
forbes-scraper/
│
├── forbes_scraper.py
├── Forbes_data.json
├── Forbes_data.csv
└── README.md
```
## ▶️ How to Run
```
Save the script as forbes_scraper.py
Run:
python forbes_scraper.py
Output files will be created in the same directory.
```
## 📈 Output Format
Example JSON Entry:
json
```
{
  "Rank": "1",
  "Name": "Elon Musk",
  "Networth": "$216 B",
  "Age": "52",
  "Country": "United States",
  "Source": "Tesla, SpaceX",
  "Industry": "Automotive"
}
```
## ⚠️ Notes

Website layout changes can affect scraping; selectors may need updates.

For large tables, scraping may take a few minutes.

## 📜 License
MIT License.


---







