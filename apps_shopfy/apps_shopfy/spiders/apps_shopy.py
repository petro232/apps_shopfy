import scrapy
from scrapy_playwright.page import PageMethod
import random

class AppsShopySpider(scrapy.Spider):
    name = "apps_shopy"
    allowed_domains = ["apps.shopify.com"]
    start_urls = ["https://apps.shopify.com/"]



    def start_requests(self):
        yield scrapy.Request("https://apps.shopify.com/search?q=apps",
                             meta={"playwright":True,"page_count":1,
                                   "playwright_context":"default",
                            "playwright_page_methods":[PageMethod
                             ("wait_for_timeout",random.randint(1000,5000)),PageMethod("add_init_script", "Object.defineProperty(navigator, 'webdriver', { get: () => undefined });"),

                             PageMethod("evaluate",f"window.scrollBy(0,{random.randint(600,1200)})")   
                            ]},callback=self.parse)


    def parse(self, response):
        count=response.meta.get("page_count",1)
        self.logger.info("processing page",count)
        self.logger.info("curent url",response.url)
        
        getting=response.css("div[data-controller='app-card']")
        for x in getting:
            name=(x.css("div.tw-text-body-sm a[href*='https']::text").get() or "").strip()
            url=x.css("div.tw-text-body-sm a::attr(href)").get()
            if url:
                full_url=response.urljoin(url)
                self.logger.info(f"Scraping app page: {full_url}")
                yield response.follow(url,callback=self.enter_link,meta={"playwright":True,"playwright_context":"default",
                                                                        "name":name,
                                                                        "url":full_url,
                                                                        "playwright_page_methods":[PageMethod
                                                                                                   ("wait_for_timeout",random.randint(200,600)) 
                                                                                                   ,PageMethod("evaluate",f"window.scrollBy(0,{random.randint(600,1200)})"),
                                                                                                    PageMethod("wait_for_timeout",random.randint(900,1600)) 
                                                                                                   ,PageMethod("click","button[data-accordion-target='button']"),
                                                                                                   PageMethod("wait_for_timeout",random.randint(4000,9000))]})
        if  count< 5:
            pagina=response.css("div a[aria-label='Go to Next Page']::attr(href)").get()
            if pagina:
                yield response.follow(pagina,callback=self.parse,meta={"playwright":True,"playwright_context":"default",
                                                                       "page_count":count+1,
                                                                       "playwright_page_methods":
                                                                       [PageMethod("wait_for_selector","div[data-controller='app-card']") 
                                                                        ,PageMethod("evaluate",f"window.scrollBy(0,{random.randint(500,1200)})")
                                                                        ]})
             


    def enter_link(self,response):
        name=response.meta["name"]
        url=response.meta["url"]

        
        rating=response.css("span.tw-text-fg-secondary::text").get() or "NONE"
        description = " ".join(response.css("div#app-details h2::text, div#app-details p::text, div#app-details li::text").getall()).strip()
        categories = [x.strip() for x in response.css("a[href*='/categories/']::text").getall() if x.strip()]

        developer=(response.css("dd.tw-text-body-sm a[href*='/partners/']::text").get()or "NONE").strip() 
        dev_address=response.css("div p.tw-text-fg-tertiary.tw-text-body-md::text").get() or "NONE"
        dev_website=response.xpath("//a[contains(text(), 'Website')]/@href").get() or "NONE"

        yield{
            "name":name,
            "url":url,
            "rating":rating,
            "description":description,
            "categories":categories,
            "developer":developer,
            "developer_address":dev_address,
            "developer_website":dev_website
        }