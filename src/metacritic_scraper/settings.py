BOT_NAME = "metacritic_scraper"

SPIDER_MODULES = ["metacritic_scraper.spiders"]
NEWSPIDER_MODULE = "metacritic_scraper.spiders"

ROBOTSTXT_OBEY = False

DOWNLOAD_DELAY = 2
RANDOMIZE_DOWNLOAD_DELAY = True
CONCURRENT_REQUESTS = 1
CONCURRENT_REQUESTS_PER_DOMAIN = 1

RETRY_ENABLED = True
RETRY_TIMES = 3
RETRY_HTTP_CODES = [403, 429, 500, 502, 503, 504]

DOWNLOADER_MIDDLEWARES = {
    "scrapy.downloadermiddlewares.useragent.UserAgentMiddleware": None,
    "scrapy_user_agents.middlewares.RandomUserAgentMiddleware": 400,
    "metacritic_scraper.middlewares.MetacriticRetryMiddleware": 550,
    "scrapy.downloadermiddlewares.retry.RetryMiddleware": 550,
}

SPIDER_MIDDLEWARES = {
    "metacritic_scraper.middlewares.MetacriticSpiderMiddleware": 543,
}

ITEM_PIPELINES = {
    "metacritic_scraper.pipelines.MetacriticPipeline": 100,
    "metacritic_scraper.pipelines.DeduplicationPipeline": 200,
    "metacritic_scraper.pipelines.JsonLinesPipeline": 300,
}

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 2
AUTOTHROTTLE_MAX_DELAY = 10
AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
AUTOTHROTTLE_DEBUG = False

HTTPCACHE_ENABLED = True
HTTPCACHE_EXPIRATION_SECS = 86400
HTTPCACHE_DIR = "httpcache"
HTTPCACHE_IGNORE_HTTP_CODES = [403, 429, 500, 502, 503, 504]

LOG_LEVEL = "INFO"
LOG_FILE = "logs/scraper.log"

FEED_EXPORT_ENCODING = "utf-8"