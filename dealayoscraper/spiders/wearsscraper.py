import scrapy
from dealayoscraper.items import DealayoItem

class DealayoSpider(scrapy.Spider):
    name = "dealayo"
    allowed_domains = ["dealayo.com"]
    start_urls = ["https://dealayo.com/clothing.html"]

    def parse(self, response):
        for wear in response.css("li.product-item"):
            url = wear.css(".product-item-details a::attr(href)").get()
            
            # FIX: Skip if the product has no URL to prevent the crash
            if not url:
                continue

            yield response.follow(
                url,
                callback=self.parse_wear,
                cb_kwargs={
                    "name": (wear.css(".product-item-details a::text").get() or "").strip(),
                    "price": wear.css(".price-final_price .price ::text").get(),
                },
            )

        # FIX: Target the exact "next" class from your screenshot
        next_page = response.css("a.action.next::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_wear(self, response, name, price):
        desc = "div.product.attribute.description"

        # Create an instance of the item
        item = DealayoItem()

        # Assign values to the fields
        item["name"] = name
        item["price"] = price
        item["url"] = response.url
        item["description"] = (response.css(f"{desc} p::text").get() or "").strip()
        item["features"] = [li.strip() for li in response.css(f"{desc} li::text").getall()]

        # Yield the item just like you did with the dict
        yield item