**Rate Limiting & Ethical Considerations**

To prevent overwhelming the Climate Action Tracker servers, the scraper enforces rate limiting and follows best practices:

**Implemented Controls**

- Download Delay → DOWNLOAD_DELAY = 3
- AutoThrottle → Dynamically adjusts request speeds based on server load.
- Obeying robots.txt → Ensures compliance with website restrictions.
- Custom User-Agent → Identifies the scraper transparently.

```python
USER_AGENT = 'LSE DS205 Web Scraper (GitHub: @sumayyamanji) (+https://lse-dsi.github.io/DS205)'
ROBOTSTXT_OBEY = True
DOWNLOAD_DELAY = 3
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 5
AUTOTHROTTLE_MAX_DELAY = 60
AUTOTHROTTLE_TARGET_CONCURRENCY = 2.0
```

These settings ensure:

- Politeness → Avoids sending too many requests at once.
- Efficiency → Increases requests when the server can handle it.
- Compliance → Prevents getting blocked due to excessive traffic.

**User-Agent Identification**
The scraper identifies itself transparently: USER_AGENT = 'LSE DS205 Web Scraper (GitHub: @sumayyamanji) (+https://lse-dsi.github.io/DS205)'
This ensures ethical scraping and avoids impersonating browsers.

**Compliance with Robots.txt**
The scraper respects robots.txt directives: ROBOTSTXT_OBEY = True
These configurations allow the scraper to collect data responsibly while minimizing its impact on the Climate Action Tracker's website.



**Data Storage & Output Format**

1. Structured Data (CSV - data/country_data.csv)
Stores quantitative and structured fields like country_name, overall_rating, flag_url.

2.  Unstructured Text (JSON - data/unstructured_text.json)
Stores long-form text with section headings and content.

3. Images (Stored in data/media/)
Extracted graphs, infographics, and flags are downloaded into a dedicated folder.


**Logging**

Logs are saved in scrapy_log.txt for later review.
- To ensure ethical scraping, logging is used for transparency and error tracking.
Preventing Harmful Scraping
- Logging errors helps detect excessive requests or blocked IPs.
- Tracking missing fields prevents scraping misleading or incomplete data.
- Logs provide transparency when reviewing scraped data.

Example Ethical Logging: 
```python 
logging.warning(f"Missing data detected for {country_name} - Page: {response.url}")
```

This prevents storing incomplete or incorrect data.


