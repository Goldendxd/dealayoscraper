BOT_NAME = "dealayoscraper"

SPIDER_MODULES = ["dealayoscraper.spiders"]
NEWSPIDER_MODULE = "dealayoscraper.spiders"

ADDONS = {}

ROBOTSTXT_OBEY = True

CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1
DOWNLOAD_TIMEOUT = 15
RETRY_TIMES = 5

DOWNLOADER_MIDDLEWARES = {
    "scrapy.downloadermiddlewares.useragent.UserAgentMiddleware": None,
    "dealayoscraper.middlewares.RandomUserAgentMiddleware": 400,
    "dealayoscraper.middlewares.RandomProxyMiddleware": 410,
}

ITEM_PIPELINES = {
    "dealayoscraper.pipelines.PriceCleanerPipeline": 300,
}

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 1
AUTOTHROTTLE_MAX_DELAY = 10

DOWNLOADER_MIDDLEWARE_RESPONSE_EXCEPTIONS = True
FEED_EXPORT_ENCODING = "utf-8"
FEED_MODE = "create"