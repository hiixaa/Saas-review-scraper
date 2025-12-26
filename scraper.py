import requests
from bs4 import BeautifulSoup
import json

def scrape_reviews():
    url = "https://www.trustradius.com/products/slack/reviews/all"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-US,en;q=0.9"
    }

    response = requests.get(url, headers=headers)

    print("Status Code:", response.status_code)

    if response.status_code != 200:
        print("Could not fetch the reviews page")
        return

    soup = BeautifulSoup(response.text, "html.parser")


    review_articles = soup.find_all("article")
    print("Articles found:", len(review_articles))

    reviews = []

    for article in review_articles:

        title_tag = article.find("h3")
        title = title_tag.text.strip() if title_tag else None


        paragraphs = article.find_all("p")
        review_text = ""
        for p in paragraphs:
            review_text += p.text.strip() + " "

        review_text = review_text.strip() if review_text else None


        rating_tag = article.find("span", class_="rating")
        date_tag = article.find("time")

        rating = rating_tag.text.strip() if rating_tag else None
        date = date_tag.text.strip() if date_tag else None

        reviews.append({
            "title": title,
            "review": review_text,
            "rating": rating,
            "date": date
        })


    with open("output/reviews.json", "w") as file:
        json.dump(reviews, file, indent=2)

    print(f"Saved {len(reviews)} reviews to output/reviews.json")


if __name__ == "__main__":
    scrape_reviews()
