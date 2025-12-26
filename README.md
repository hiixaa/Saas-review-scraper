# SaaS Review Scraper

## Overview

This project is a Python script that scrapes user reviews of a SaaS product from a public review platform and stores them in JSON format.
The script focuses on extracting useful review information such as review title, review content, rating (if available), and date (if available).

---

## Data Source

* TrustRadius was selected because it provides publicly accessible review pages with a consistent HTML structure that can be reliably parsed using standard Python libraries.

---

## Features

* Scrapes multiple user reviews from a product review page
* Extracts review title and review text
* Attempts to extract rating and review date where available
* Handles missing fields gracefully
* Saves the extracted data in a structured JSON file

---

## Tech Stack

* Python 3
* requests
* beautifulsoup4

---

## Project Structure

```
review_scraper/
│
├── scraper.py
├── README.md
├── requirements.txt
└── output/
    └── reviews.json
```

---

## Setup Instructions

1. Clone or download the repository
2. Navigate to the project directory
3. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
5. Run the script:

   ```bash
   python scraper.py
   ```

---

## Output

* The scraped reviews are saved in:

  ```
  output/reviews.json
  ```
* The output file contains a list of review objects in JSON format.

---

## Limitations

* Some review platforms use bot protection, which restricts direct scraping
* TrustRadius was used as a stable alternative source
* Certain fields such as rating or date may not be present for all reviews
* Pagination support can be added if a larger number of reviews is required

---

