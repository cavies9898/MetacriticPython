import json
from itemadapter import ItemAdapter
from metacritic_scraper.items import MetacriticGameItem
from scrapy.exceptions import DropItem


class MetacriticPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        if adapter.get("metascore"):
            try:
                adapter["metascore"] = int(adapter["metascore"])
            except (ValueError, TypeError):
                adapter["metascore"] = None
        
        if adapter.get("user_score"):
            try:
                adapter["user_score"] = float(adapter["user_score"])
            except (ValueError, TypeError):
                adapter["user_score"] = None
        
        if adapter.get("release_date"):
            adapter["release_date"] = adapter["release_date"].strip()
        
        return item


class DeduplicationPipeline:
    def __init__(self):
        self.seen_titles = set()
    
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        title = adapter.get("title")
        
        if title and title in self.seen_titles:
            spider.logger.debug(f"Duplicate item dropped: {title}")
            raise DropItem(f"Duplicate item: {title}")
        
        if title:
            self.seen_titles.add(title)
        
        return item


class JsonLinesPipeline:
    def __init__(self):
        self.file = None
    
    def open_spider(self, spider):
        self.file = open("output/games.jsonl", "w", encoding="utf-8")
    
    def close_spider(self, spider):
        if self.file:
            self.file.close()
    
    def process_item(self, item, spider):
        line = json.dumps(ItemAdapter(item).asdict(), ensure_ascii=False) + "\n"
        self.file.write(line)
        return item