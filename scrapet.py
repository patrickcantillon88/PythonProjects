import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

urls = [
    "https://www.theregister.com/software/",
    "https://www.theregister.com/software/earlier/1/",
    "https://www.theregister.com/software/earlier/2/",
    "https://www.theregister.com/software/earlier/3/",
    "https://www.theregister.com/software/earlier/4/",
    "https://www.theregister.com/software/earlier/5/",
    "https://www.theregister.com/software/earlier/6/",
    "https://www.theregister.com/software/earlier/7/",
    "https://www.theregister.com/software/earlier/8/",
    "https://www.theregister.com/software/earlier/9/",
    "https://www.theregister.com/software/earlier/10/",
    "https://www.theregister.com/software/earlier/11/",
    "https://www.theregister.com/software/earlier/12/"
]

headers = {"User-Agent": "Mozilla/5.0"}
all_article_data = []

for url in urls:
    print(f"Scraping {url}...")
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Find all article links
    links = soup.find_all("a", href=True)
    
    for link in links:
        href = link['href']
        if "/202" in href:
            full_url = urljoin(url, href)
            title = link.get_text(strip=True) or "No title"
            # Check for duplicates
            if not any(article["url"] == full_url for article in all_article_data):
                all_article_data.append({"title": title, "url": full_url})

# Write to CSV file - one URL per line
with open("scraped_articles.csv", "w", newline="", encoding="utf-8") as csvfile:
    for article in all_article_data:
        csvfile.write(article["url"] + "\n")

print(f"Scraped {len(all_article_data)} unique articles to scraped_articles.csv")