**Data Dictionary**

**Structured Data Fields (Stored in data/country_data.csv)**

country_name
- The name of the country being analyzed.

page_url
- The full URL of the page scraped.

page_name
- The section of the country's page (e.g., targets, net-zero-targets, policies-action).

flag_url
- The direct URL to the country's flag image.

overall_rating
- The overall climate rating given by Climate Action Tracker (e.g., "Highly Insufficient").



**Unstructured Text Fields (Stored in data/unstructured_text.json)**

country_name
- The name of the country being analyzed.

page_name
- The section of the country's page (e.g., targets, net-zero-targets, policies-action).

sections
- A list of structured text sections extracted from the page. Each section contains:
    - heading: The section heading (e.g., "2030 Emissions Target").
    - content: The extracted text content related to that heading.

ratings_matrix
- A structured table containing rating data. Each entry contains:
    - heading: The rating category (e.g., "Net Zero Target").
    - content: The rating value or description (e.g., "Insufficient").

images
- A list of image URLs found on the page, including graphs, charts, and infographics.

high_res_image
- The URL of a high-resolution version of a relevant image (if available).


**Image Data (Stored in data/media/)**

- All image files are downloaded and saved in this folder.

- Image filenames will be structured as country_page_imageX.jpg (e.g., argentina_targets_image1.jpg).

- If the website does not provide downloadable images, only the URLs will be stored in unstructured_text.json.


