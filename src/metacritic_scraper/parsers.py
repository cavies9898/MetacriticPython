from scrapy.selector import Selector
from typing import List, Optional
from metacritic_scraper.loaders import MetacriticItemLoader
from metacritic_scraper.items import MetacriticItem, ReviewItem


class MetacriticParser:
    GAME_LINK_SELECTOR = '//a[@class="title"]/@href'
    NEXT_PAGE_SELECTOR = '//span[@class="flipper next"]/a/@href'
    
    TITLE_SELECTOR = '//h1[@class="product_title"]/a/h1/text()'
    PLATFORM_SELECTOR = '//span[@class="platform"]/a/text()'
    METASCORE_SELECTOR = '//div[@class="metascore_w large game positive"]/text()'
    USER_SCORE_SELECTOR = '//div[@class="metascore_w user large game positive"]/text()'
    RELEASE_DATE_SELECTOR = '//li[@class="summary_detail release_data"]//span[@class="data"]/text()'
    GENRE_SELECTOR = '//li[@class="summary_detail product_genre"]//span[@class="data"]/text()'
    DEVELOPER_SELECTOR = '//li[@class="summary_detail developer"]//span[@class="data"]/text()'
    PUBLISHER_SELECTOR = '//li[@class="summary_detail publisher"]//span[@class="data"]/text()'
    SUMMARY_SELECTOR = '//div[@class="summary_deck"]/span/text()'
    
    REVIEW_LINK_SELECTOR = '//div[@class="review_section"]//a[@class="review_action"]/@href'
    REVIEW_SCORE_SELECTOR = '//div[@class="review_grade"]/div/text()'
    REVIEW_AUTHOR_SELECTOR = '//div[@class="review_critic"]/a/text()'
    REVIEW_DATE_SELECTOR = '//div[@class="review_date"]/text()'
    REVIEW_EXCERPT_SELECTOR = '//div[@class="review_body"]/text()'

    def extract_game_links(self, response: Selector) -> List[str]:
        return response.xpath(self.GAME_LINK_SELECTOR).getall()

    def extract_next_page(self, response: Selector) -> Optional[str]:
        return response.xpath(self.NEXT_PAGE_SELECTOR).get()

    def extract_review_links(self, response: Selector) -> List[str]:
        return response.xpath(self.REVIEW_LINK_SELECTOR).getall()

    def populate_item(self, loader: MetacriticItemLoader, response: Selector) -> None:
        loader.add_xpath("title", self.TITLE_SELECTOR)
        loader.add_xpath("platform", self.PLATFORM_SELECTOR)
        loader.add_xpath("metascore", self.METASCORE_SELECTOR)
        loader.add_xpath("user_score", self.USER_SCORE_SELECTOR)
        loader.add_xpath("release_date", self.RELEASE_DATE_SELECTOR)
        loader.add_xpath("genre", self.GENRE_SELECTOR)
        loader.add_xpath("developer", self.DEVELOPER_SELECTOR)
        loader.add_xpath("publisher", self.PUBLISHER_SELECTOR)
        loader.add_xpath("summary", self.SUMMARY_SELECTOR)
        loader.add_value("url", response.url)

    def populate_review(self, loader: MetacriticItemLoader, response: Selector) -> None:
        loader.add_xpath("title", self.REVIEW_AUTHOR_SELECTOR)
        loader.add_xpath("score", self.REVIEW_SCORE_SELECTOR)
        loader.add_xpath("author", self.REVIEW_AUTHOR_SELECTOR)
        loader.add_xpath("date", self.REVIEW_DATE_SELECTOR)
        loader.add_xpath("excerpt", self.REVIEW_EXCERPT_SELECTOR)
        loader.add_value("url", response.url)