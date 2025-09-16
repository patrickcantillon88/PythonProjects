import scrapy
from scrapy.crawler import CrawlerProcess

class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ['http://quotes.toscrape.com/tag/humor/']
    
    def parse(self, response):
        for quote in response.css('div.quote'):
            text = quote.css('span.text::text').get()
            author = quote.css('small.author::text').get()
            print(f"Quote: {text}")
            print(f"Author: {author}")
            print("-" * 50)

if __name__ == "__main__":
    process = CrawlerProcess({
        'USER_AGENT': 'quotes-scraper'
    })
    process.crawl(QuotesSpider)
    process.start()