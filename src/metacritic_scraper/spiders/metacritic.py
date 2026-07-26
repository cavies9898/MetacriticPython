import scrapy
import json
from metacritic_scraper.items import MetacriticGameItem
from itemloaders import ItemLoader
from typing import AsyncIterator, Any


class MetacriticSpider(scrapy.Spider):
    name = "metacritic"
    allowed_domains = ["backend.metacritic.com", "www.metacritic.com"]
    
    BASE_API = "https://backend.metacritic.com/finder/metacritic/web"
    API_KEY = "1MOZgmNFxvmljaQR1X9KAij9Mo4xAY3u"
    
    def __init__(self, platform=None, sort_by="metaScoreDesc", pages=5, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.platform = platform
        self.sort_by = sort_by
        self.max_pages = int(pages)
        self._page = 1

    async def start(self) -> AsyncIterator[Any]:
        params = {
            "componentName": "finder",
            "componentDisplayName": "Finder",
            "componentType": "GameListing",
            "productType": "games",
            "page": 1,
            "pageSize": 24,
            "sortBy": self.sort_by,
        }
        
        if self.platform:
            params["platform"] = self.platform
        
        url = self._build_url(params)
        yield scrapy.Request(
            url=url,
            callback=self.parse_api,
            meta={"page": 1, "params": params}
        )

    def _build_url(self, params):
        param_str = "&".join(f"{k}={v}" for k, v in params.items())
        return f"{self.BASE_API}?{param_str}"

    def parse_api(self, response):
        page = response.meta["page"]
        params = response.meta["params"]
        
        try:
            data = json.loads(response.text)
        except json.JSONDecodeError:
            self.logger.error(f"Failed to parse JSON from {response.url}")
            return
        
        items = data.get("data", {}).get("items", [])
        self.logger.info(f"Page {page}: Found {len(items)} games")
        
        for game in items:
            yield self._extract_game(game)
        
        # Use pagination from API response links
        links = data.get("links", {})
        next_link = links.get("next", {})
        next_href = next_link.get("href")
        
        if next_href and page < self.max_pages:
            next_page = page + 1
            # Extract params from next link or use current params with updated page
            next_params = params.copy()
            next_params["page"] = next_page
            next_url = self._build_url(next_params)
            yield scrapy.Request(
                url=next_url,
                callback=self.parse_api,
                meta={"page": next_page, "params": next_params}
            )

    def _extract_game(self, game_data):
        loader = ItemLoader(item=MetacriticGameItem())
        
        loader.add_value("title", game_data.get("title"))
        loader.add_value("metascore", game_data.get("criticScoreSummary", {}).get("score"))
        loader.add_value("user_score", game_data.get("userScore", {}).get("score"))
        loader.add_value("release_date", game_data.get("releaseDate"))
        loader.add_value("platform", game_data.get("platform"))
        loader.add_value("genres", [g.get("name") for g in game_data.get("genres", [])])
        loader.add_value("summary", game_data.get("description"))
        # Use seoUrl for the game URL
        seo_url = game_data.get("seoUrl") or game_data.get("url", "")
        if seo_url and not seo_url.startswith("http"):
            seo_url = f"https://www.metacritic.com{seo_url}"
        loader.add_value("url", seo_url)
        
        return loader.load_item()