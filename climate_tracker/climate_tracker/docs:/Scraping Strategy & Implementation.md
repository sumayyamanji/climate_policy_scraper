**Scraping Strategy & Implementation**


**Overview**
This document outlines the scraping methodology, URL structure, data extraction techniques, and technical strategies used to ensure efficient and ethical data collection from Climate Action Tracker.


**Target Website & URL Structure**

The Climate Action Tracker website provides structured data on country-specific climate policies. Each country has multiple pages with different sections.

URL Structure
Each country page follows a standardized URL format:
https://climateactiontracker.org/countries/{country}/{page}/

where:
{country} → The lowercase country name with hyphens replacing spaces (e.g., united-states → united-states).
{page} → The specific section (e.g., targets, net-zero-targets, policies-action).

E.g.
Argentina, targets:
https://climateactiontracker.org/countries/argentina/targets/

USA, net-zero-targets:
https://climateactiontracker.org/countries/usa/net-zero-targets/



**Scrapy Implementation**

Spider Configuration (climate_action_tracker.py)

- Dynamic URL Generation: The spider constructs URLs dynamically based on predefined country and page lists.
- Automatic Request Handling: Scrapy sends requests to each page and extracts the required data.



**Data Extraction Strategy**

1. Section headings: main_heading = section.css('h3::text').get(default="Miscellaneous").strip()

2. Processing paragraphs and bold subheadings: 
    ```python
        bold_subheadings = paragraph.css('strong::text, b::text').getall()
        paragraph_texts = paragraph.css('::text').getall()

    Bold subheadings are extracted separately.
    If the number of bold subheadings matches the number of paragraphs, the bold text is treated as the section name.
    If no bold subheading is found, the paragraph is grouped under the current section heading.

3. Handling bullet points 
    Bullet points inside unordered lists are extracted: 
    ```python
    for bullet in paragraph.css('li'):
    bullet_text = bullet.css('::text, strong::text, b::text').getall()
    formatted_bullet = "• " + " ".join([text.strip() for text in bullet_text if text.strip()])
    content_accumulator.append(formatted_bullet)

4. Storing data in a dictionary, where 
    heading → Section/Subheading Name
    content → Paragraph text or bullet points
    ```python
    structured_data.append({'heading': current_heading, 'content': " ".join(content_accumulator)})

Additionally we have: 
Page Title: response.css('title::text').get()

Flag Image URL: response.css('.headline__flag img::attr(src)').get()

Overall Rating: response.css('.ratings-matrix__overall dd::text').get(default='').strip()

Text Content: Extracted using a combination of <p> and <h3> tags in div.content-section

Ratings Matrix: .net-zero-ratings-matrix__cell-header and .net-zero-ratings-matrix__cell-body p::text

Images (Graphs): response.css('img::attr(src)').getall()



**Extracting Structured Text Content**
The extract_sections() function is designed to extract headings, bold subheadings, bullet points, and paragraph text from the Climate Action Tracker website. The function carefully structures the extracted text using a dictionary-based approach, ensuring that text is correctly assigned to its respective section.

How It Works
1. Identifies Major Sections (<h3> Headings)
    - Each major section is defined by an <h3> heading inside div.content-section.
    - If no heading is detected, the section is labeled "Miscellaneous" to ensure all content is categorized.

2. Extracts Paragraphs & Bold Subheadings (<p>, <strong>, <b>)
    - It differentiates between normal text and bold subheadings.
    - Bold subheadings (e.g., <strong>...</strong> and <b>...</b>) often indicate subcategories or section labels.
    - A dictionary-based structure is used to match headings to relevant text.

3. Handles Bullet Points (<li>)
    - Bullet points inside <ul> lists are extracted separately.
    - They are formatted with • for readability.

4. Assigns Data Using a Dictionary
- Each heading/subheading is mapped to its respective content.
- A dictionary is created for structured extraction: main_heading = section.css('h3::text').get(default="Miscellaneous").strip()
- If no heading is found, it defaults to "Miscellaneous". This ensures all content is stored under a category.

Handling Missing Data & Errors
- Using .get(default='') to avoid NoneType errors.
- Checking URL validity before making a request.
- Logging errors when pages return 404 or 403.



**Rate Limiting & Ethical Considerations**

To prevent overwhelming the Climate Action Tracker servers, the scraper enforces rate limiting and follows best practices:

Implemented Controls

Download Delay → DOWNLOAD_DELAY = 3

AutoThrottle → Dynamically adjusts request speeds based on server load.

Obeying robots.txt → Ensures compliance with website restrictions.

Custom User-Agent → Identifies the scraper transparently.


**Logging** 
## **📝 Logging & Error Handling**
To ensure the scraper runs efficiently and handles errors properly, logging is implemented. It tracks requests, errors, and missing data.

Logging Features
- INFO Logs → Track requests being sent.
- WARNING Logs → Detect missing fields or incorrect data formats.
- ERROR Logs → Capture failed requests.

Example Code
The spider includes an **error handler** that logs failed requests:
```python
import logging

def error_handler(self, failure):
    """Handle failed requests and log errors."""
    logging.error(f"Request failed: {failure.request.url} - {failure.value}")
    ```

Additionally, each request is logged when Scrapy starts: logging.info(f"Requesting URL: {url}")
```

**Benefits of Logging**
- Debugging issues with failed requests
- Monitoring rate limiting & banned IPs
- Tracking missing data (e.g., empty response fields)

Logs are saved in scrapy_log.txt for later review.


