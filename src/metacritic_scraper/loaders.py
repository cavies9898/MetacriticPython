from itemloaders import ItemLoader
from itemloaders.processors import TakeFirst, MapCompose, Join
from scrapy.selector import Selector
from w3lib.html import remove_tags, replace_escape_chars
import re


def clean_text(text: str) -> str:
    if text:
        text = replace_escape_chars(text)
        text = remove_tags(text)
        text = re.sub(r"\s+", " ", text).strip()
    return text


def clean_score(text: str) -> str:
    if text:
        return clean_text(text).replace("tbd", "N/A")
    return text


def clean_date(text: str) -> str:
    if text:
        return clean_text(text).replace("(", "").replace(")", "")
    return text


class MetacriticItemLoader(ItemLoader):
    default_output_processor = TakeFirst()
    
    title_in = MapCompose(clean_text)
    platform_in = MapCompose(clean_text)
    metascore_in = MapCompose(clean_score)
    user_score_in = MapCompose(clean_score)
    release_date_in = MapCompose(clean_date)
    genre_in = MapCompose(clean_text)
    developer_in = MapCompose(clean_text)
    publisher_in = MapCompose(clean_text)
    summary_in = MapCompose(clean_text)
    url_in = MapCompose(clean_text)
    
    score_in = MapCompose(clean_score)
    author_in = MapCompose(clean_text)
    date_in = MapCompose(clean_date)
    excerpt_in = MapCompose(clean_text)
    url_in = MapCompose(clean_text)