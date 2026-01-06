import scrapy
import re
from urllib.parse import urljoin

class VonSpider(scrapy.Spider):
    name = "von"
    allowed_domains = ["yoruba.von.gov.ng"]
    
    CATEGORIES = ['nigeria', 'business', 'sports', 'africa', 'health', 'entertainment']
    MAX_PAGES_PER_CATEGORY = 30
    
    def start_requests(self):
        base_url = 'https://yoruba.von.gov.ng/category/{}/'
        for category in self.CATEGORIES:
            url = base_url.format(category)
            yield scrapy.Request(url=url, callback=self.parse_category_page, meta={'category': category, 'page': 1})
    
    def parse_category_page(self, response):
        category = response.meta.get('category', '')
        page = response.meta.get('page', 1)
        
        self.logger.info(f'Parsing page {page} for category {category}')
        
        article_links = response.css('article div.item-inner h2 a::attr(href)').getall()
        
        if not article_links:
            self.logger.info(f'No articles found on page {page} for category {category}')
            return
        
        self.logger.info(f'Found {len(article_links)} articles on page {page} for category {category}')
        
        for link in article_links:
            article_url = urljoin(response.url, link)
            yield scrapy.Request(
                url=article_url,
                callback=self.parse_article,
                meta={'category': category}
            )
        
        next_page_link = None
        
        next_page_selectors = [
            'a.next.page-numbers::attr(href)',
            'a.next::attr(href)',
            '.pagination a.next::attr(href)',
            '.nav-links a.next::attr(href)',
            'a[rel="next"]::attr(href)',
            '.page-numbers a.next::attr(href)',
        ]
        
        for selector in next_page_selectors:
            next_page_link = response.css(selector).get()
            if next_page_link:
                self.logger.info(f'Found next page link using selector: {selector}')
                break
        
        if not next_page_link and page < self.MAX_PAGES_PER_CATEGORY:
            next_page_num = page + 1
            if page == 1:
                next_page_link = f'{response.url}page/{next_page_num}/'
            else:
                base_url = response.url.rsplit('/page/', 1)[0] if '/page/' in response.url else response.url.rstrip('/')
                next_page_link = f'{base_url}/page/{next_page_num}/'
            self.logger.info(f'Constructed next page URL: {next_page_link}')
        
        if next_page_link and page < self.MAX_PAGES_PER_CATEGORY:
            next_page = page + 1
            next_page_url = urljoin(response.url, next_page_link)
            self.logger.info(f'Following to page {next_page} for category {category}: {next_page_url}')
            yield scrapy.Request(
                url=next_page_url,
                callback=self.parse_category_page,
                meta={'category': category, 'page': next_page},
                dont_filter=False
            )
    
    def parse_article(self, response):
        def clean_text(text_list):
            if not text_list:
                return ''
            text = ' '.join(text_list) if isinstance(text_list, list) else text_list
            text = re.sub(r'\s+', ' ', text)
            text = text.replace('\r', ' ').replace('\n', ' ').replace('\t', ' ')
            return text.strip()
        
        categories = response.css('div.term-badges span a::text').getall()
        if not categories:
            categories = [response.meta.get('category', '').title()]
        
        title = response.css('h1.entry-title::text, h1.post-title::text, article h1::text').get()
        if not title:
            title = response.css('h2 a::text').get()
        title = clean_text([title]) if title else ''
        
        author = response.css('div.post-meta a::text, span.author::text, .author-name::text').get()
        if not author:
            author = response.css('div.post-meta a i::text').get()
        author = clean_text([author]) if author else ''
        
        date = response.css('div.post-meta span time::text, time::text, .post-date::text').get()
        if not date:
            date = response.css('time::attr(datetime)').get()
        date = clean_text([date]) if date else ''
        
        article_content = response.css('div.entry-content p::text, div.post-content p::text, article p::text').getall()
        if not article_content:
            article_content = response.css('div.post-summary::text, div.entry-summary::text').getall()
        article_text = clean_text(article_content)
        
        url = response.url
        
        yield {
            'categories': ', '.join([clean_text([cat]) for cat in categories]) if categories else '',
            'title': title,
            'author': author,
            'date': date,
            'article': article_text,
            'url': url
        }
