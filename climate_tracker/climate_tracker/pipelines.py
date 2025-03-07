import csv
import json
import os

class ClimateTrackerPipeline:
    def open_spider(self, spider):
        """Initialize CSV and JSON files when the spider starts."""
        os.makedirs("data", exist_ok=True)
        
        # Open CSV file
        self.csv_file = open("data/country_data.csv", "w", newline="", encoding="utf-8")
        self.csv_writer = csv.writer(self.csv_file)
        
        # Define CSV column headers
        self.csv_writer.writerow(["country_name", "page_url", "page_name", "flag_url", "overall_rating"])
        
        # Open JSON file
        self.json_file = open("data/unstructured_text.json", "w", encoding="utf-8")
        self.json_data = []
    
    def process_item(self, item, spider):
        """Process and store each scraped item."""
        # Write structured data to CSV
        self.csv_writer.writerow([
            item.get("country_name", ""),
            item.get("page_url", ""),
            item.get("page_name", ""),
            item.get("flag_url", ""),
            item.get("overall_rating", "")
        ])
        
        # Append unstructured text data for JSON storage
        self.json_data.append({
            "country_name": item.get("country_name", ""),
            "page_name": item.get("page_name", ""),
            "sections": item.get("sections", []),
            "ratings_matrix": item.get("ratings_matrix", []),
            "images": item.get("images", [])
        })
        
        return item
    
    def close_spider(self, spider):
        """Save JSON file and close CSV when the spider stops."""
        json.dump(self.json_data, self.json_file, indent=4, ensure_ascii=False)
        self.json_file.close()
        self.csv_file.close()
        
ITEM_PIPELINES = {
    "climate_tracker.pipelines.ClimateTrackerPipeline": 300,
}

