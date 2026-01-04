import scrapy
# scrapy crawl quotes -O quote5.csv

class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = [
        # 'https://yoruba.von.gov.ng/category/nigeria/',
        'https://yoruba.von.gov.ng/category/business/',
        # 'https://yoruba.von.gov.ng/category/sports/page/2/',
        # 'https://yoruba.von.gov.ng/category/africa/page/3/',
        # 'https://yoruba.von.gov.ng/category/africa/page/4/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/5/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/6/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/7/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/8/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/9/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/10/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/11/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/12/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/13/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/14/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/15/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/16/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/17/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/18/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/19/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/20/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/21/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/22/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/23/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/24/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/25/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/26/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/27/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/28/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/29/',
        # 'https://yoruba.von.gov.ng/category/nigeria/page/30/',
        # 'https://yoruba.von.gov.ng/category/sports/page/9/',
        # 'https://yoruba.von.gov.ng/category/sports/page/10/',
        # 'https://yoruba.von.gov.ng/category/sports/page/11/',
        # 'https://yoruba.von.gov.ng/category/sports/page/12/',
        # 'https://yoruba.von.gov.ng/category/sports/page/13/',
        # 'https://yoruba.von.gov.ng/category/sports/page/14/',
        # 'https://yoruba.von.gov.ng/category/sports/page/15/',
        # 'https://yoruba.von.gov.ng/category/sports/page/16/',
        # 'https://yoruba.von.gov.ng/category/sports/page/17/',
        # 'https://yoruba.von.gov.ng/category/sports/page/18/',
        # 'https://yoruba.von.gov.ng/category/health/page/19/',
        # 'https://yoruba.von.gov.ng/category/health/page/20/',
    ]

    def parse(self, response):
        for quote in response.css('article div.item-inner'):
            yield {
                'categories': quote.css('div.term-badges span a::text').getall(),
                'title': quote.css('h2 a::text').getall(),
                'author': quote.css('div.post-meta a i::text').getall(),
                'date': quote.css('div.post-meta span time::text').getall(),
                'article': quote.css('div.post-summary::text').getall(),

            }