import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = 'http://quotes.toscrape.com/tag/humor/'
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        quotes = soup.find_all('div', class_='quote')
        
        print(f"Found {len(quotes)} quotes:")
        print("-" * 50)
        
        for i, quote in enumerate(quotes, 1):
            text = quote.find('span', class_='text').get_text()
            author = quote.find('small', class_='author').get_text()
            print(f"{i}. {text}")
            print(f"   - {author}")
            print()
            
    except requests.RequestException as e:
        print(f"Error fetching the page: {e}")
    except Exception as e:
        print(f"Error parsing the page: {e}")

if __name__ == "__main__":
    scrape_quotes()