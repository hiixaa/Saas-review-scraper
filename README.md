SaaS Review Scraper
Overview
This project is a Python-based script that scrapes user reviews for a SaaS product from a public review platform and stores them in JSON format.
The main goal of the project is to collect structured review data such as review title, review text, rating (if available), and date (if available) for further analysis.
The script was developed as part of a coding assignment focused on web scraping, data extraction, and clean output formatting.
Source Used
TrustRadius (SaaS product review platform)
TrustRadius was chosen because it provides publicly accessible review pages with a stable HTML structure suitable for scraping.
Features
Scrapes multiple user reviews from a product review page
Extracts review title and review content
Attempts to extract rating and date where available
Handles missing fields safely without breaking the script
Saves all extracted data in a structured JSON file
Tech Stack
Python 3
requests
beautifulsoup4
Project Structure
review_scraper/
│
├── scraper.py
├── README.md
├── requirements.txt
└── output/
    └── reviews.json
Setup Instructions
Clone or download the project folder
Navigate to the project directory
Create and activate a virtual environment:
python3 -m venv venv
source venv/bin/activate
Install the required libraries:
pip install -r requirements.txt
Run the script:
python scraper.py
Output
The extracted reviews are saved in:
output/reviews.json
The output file contains a list of review objects in JSON format.
Assumptions and Limitations
Some review platforms use bot protection, which limits direct scraping
TrustRadius was used as a reliable alternative source
Certain fields such as rating or date may not be available for all reviews
Pagination handling can be added if scraping a larger number of reviews is required
Sample Use Case
This script can be used for:
Collecting product feedback
Basic sentiment or trend analysis
Market or competitor research
