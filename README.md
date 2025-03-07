**Summative 1**

https://github.com/lse-ds205/problem-set-1-ds205-2025-sumayyamanji

This project scrapes climate policy data from Climate Action Tracker for multiple countries. The collected data includes:

Structured data (ratings, policy summaries, numerical indicators)
Unstructured data (text content, descriptions)
Images (flags, high-resolution graphics) The goal is to create a dataset that helps analyse the differences in climate policies across countries.

climate_tracker/
├── scrapy.cfg
├── README.md
├── logs/
├── data/
│   ├── country_data.csv
│   ├── structured_data.csv
│   └── unstructured_text.json
└── climate_tracker/
    ├── __init__.py
    ├── items.py
    ├── middlewares.py
    ├── pipelines.py
    ├── settings.py
    ├── spiders/
    │   ├── __init__.py
    │   └── climate_action_tracker.py
    ├── docs/
    │   ├── data_dictionary.md
    │   ├── scraping_strategy.md
    │   └── ethical_considerations.md
    └── tests/
        ├── test_spider.py
        └── test_scraper.py

**Output** 

Structured data: data/country_data.csv

Unstructured data: data/unstructured_text.json

Country data: data/country_data.csv


**Note:** Scrapy completes successfully but does not print "Finished", so the test assertion may need adjusting
