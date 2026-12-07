# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
from scrapy.exceptions import DropItem


class PriceCleanerPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        raw = adapter.get("price")

        if not raw:
            raise DropItem(f"Missing price: {adapter.get('url')}")

        cleaned = raw.replace("NPR", "").replace("\xa0", "").replace(",", "").strip()
        adapter["price"] = float(cleaned)
        return item
