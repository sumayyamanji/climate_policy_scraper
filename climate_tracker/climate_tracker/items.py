import scrapy

class ClimateTrackerItem(scrapy.Item):
    # Basic country details
    country_name = scrapy.Field()
    page_url = scrapy.Field()
    page_name = scrapy.Field()
    
    # Ratings & metadata
    overall_rating = scrapy.Field()
    flag_url = scrapy.Field()  # ✅ Stores the flag URL
    
    # Extracted text content
    sections = scrapy.Field()  # ✅ Stores structured text content (headings + paragraphs) for all pages
    ratings_matrix = scrapy.Field()  # ✅ Tabular rating data (if available)
    
    # Image data
    images = scrapy.Field()  # ✅ List of extracted image URLs
    high_res_image = scrapy.Field()  # ✅ Stores high-resolution image (if found)



