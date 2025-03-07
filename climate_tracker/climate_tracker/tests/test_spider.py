import scrapy
from scrapy.http import HtmlResponse

from climate_tracker.spiders.climate_action_tracker import ClimateActionTrackerSpider

def test_parse():
    """Test the `parse` function to ensure it extracts data correctly."""
    spider = ClimateActionTrackerSpider()
    test_url = "https://climateactiontracker.org/countries/germany/targets/"
    html_content = '''
    <html>
        <body>
            <div class="headline__flag">
                <img src="/images/germany_flag.png" />
            </div>
        </body>
    </html>
    '''
    response = HtmlResponse(url=test_url, body=html_content, encoding="utf-8")
    result = list(spider.parse(response))

    assert result[0]["country_name"] == "germany"
    assert result[0]["page_url"] == test_url
    assert result[0]["flag_url"] == "https://climateactiontracker.org/images/germany_flag.png"

