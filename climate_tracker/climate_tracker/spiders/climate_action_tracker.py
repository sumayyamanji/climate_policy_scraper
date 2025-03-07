import scrapy
import logging

class ClimateActionTrackerSpider(scrapy.Spider):
    name = "climate_action_tracker"
    allowed_domains = ["climateactiontracker.org"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.pages = [
            "", "targets", "policies-action", "2035-ndc", "net-zero-targets", "assumptions", "sources"
        ]

        self.countries = [
            "argentina", "australia", "bhutan", "brazil", "canada", "chile", "china", 
            "colombia", "costa-rica", "eu", "egypt", "ethiopia", "gabon", "germany", 
            "india", "indonesia", "iran", "japan", "kazakhstan", "kenya", "mexico", 
            "morocco", "nepal", "new-zealand", "nigeria", "norway", "peru", 
            "philippines", "russian-federation", "saudi-arabia", "singapore", 
            "south-africa", "south-korea", "switzerland", "thailand", "gambia", 
            "turkey", "uae", "ukraine", "uk", "usa", "vietnam"
        ]

        self.start_urls = [
            f"https://climateactiontracker.org/countries/{country}/{page}/".strip("/")
            for country in self.countries
            for page in self.pages
        ]

    def parse(self, response):
        """Extract country data from each page."""
        logging.info(f"Processing page: {response.url}")

        # Extract country and page name safely
        url_parts = response.url.rstrip("/").split("/")
        country_name = url_parts[-2] if len(url_parts) > 3 else None  # Avoid index errors
        page_name = url_parts[-1] if len(url_parts) > 3 else "main"

        if not country_name:
            logging.warning(f"Could not extract country name from {response.url}")
            return

        # Extract flag, rating, and metadata
        flag_url = response.css('.headline__flag img::attr(src)').get()
        overall_rating = response.css('.ratings-matrix__overall dd::text').get(default="").strip()
        flag_url = response.urljoin(flag_url) if flag_url else None

        if not flag_url:
            logging.warning(f"Missing flag URL for {country_name}")

        # Extract structured text content
        sections = self.extract_sections(response)

        # Extract Ratings Matrix Table
        matrix_data = []
        categories = response.css(".net-zero-ratings-matrix__cell-header::text").getall()
        values = response.css(".net-zero-ratings-matrix__cell-body p::text").getall()
        for i in range(min(len(categories), len(values))):
            matrix_data.append({'heading': categories[i].strip(), 'content': values[i].strip()})

        # Extract images (both low and high-res)
        images = response.css("img::attr(src)").getall()
        high_res_image = next((response.urljoin(img) for img in images if "highres" in img), None)
        image_urls = [response.urljoin(img) for img in images if "logo" not in img]

        yield {
            'country_name': country_name,
            'page_url': response.url,
            'page_name': page_name,
            'flag_url': flag_url,
            'overall_rating': overall_rating,
            'sections': sections,
            'ratings_matrix': matrix_data,
            'images': image_urls,
            'high_res_image': high_res_image
        }

    def extract_sections(self, response):
        """Extract headings, paragraphs, bullet points, and bold subheadings."""
        sections = response.css('div.content-section')
        structured_data = []

        for section in sections:
            main_heading = section.css('h3::text').get(default="Miscellaneous").strip()
            content_accumulator = []
            current_heading = ""

            for paragraph in section.css('div.content-section__content p, ul'):
                bold_subheadings = paragraph.css('strong::text, b::text').getall()
                paragraph_texts = paragraph.css('::text').getall()

                if bold_subheadings and len(paragraph_texts) == len(bold_subheadings):
                    if current_heading and content_accumulator:
                        structured_data.append({'heading': current_heading, 'content': " ".join(content_accumulator)})
                        content_accumulator = []
                    current_heading = " ".join([text.strip() for text in bold_subheadings if text.strip()])
                else:
                    text_content = " ".join([text.strip() for text in paragraph_texts if text.strip()])
                    content_accumulator.append(text_content)

                # Handle bullet points
                for bullet in paragraph.css('li'):
                    bullet_text = bullet.css('::text, strong::text, b::text').getall()
                    formatted_bullet = "• " + " ".join([text.strip() for text in bullet_text if text.strip()])
                    content_accumulator.append(formatted_bullet)

            if main_heading and not current_heading:
                current_heading = main_heading.strip()

            if current_heading and content_accumulator:
                structured_data.append({'heading': current_heading, 'content': " ".join(content_accumulator)})

        return structured_data

    def error_handler(self, failure):
        """Handle failed requests and log errors."""
        logging.error(f"Request failed: {failure.request.url} - {failure.value}")

