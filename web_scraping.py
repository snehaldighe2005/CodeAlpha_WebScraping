import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

# Website URL
url = "https://books.toscrape.com/"

# Store book information
books_data = []

# Create session
session = requests.Session()

# Set browser-like headers
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

print("Starting Web Scraping...")

try:
    while url:

        # Connect to website
        response = session.get(url, timeout=30)
        response.raise_for_status()

        print("Website connected successfully!")

        # Read HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all books
        books = soup.find_all(
            "article",
            class_="product_pod"
        )

        # Extract book details
        for book in books:

            title = book.h3.a["title"]

            price = book.find(
                "p",
                class_="price_color"
            ).get_text(strip=True)

            rating = book.p["class"][1]

            books_data.append({
                "Book Name": title,
                "Price": price,
                "Rating": rating
            })

        print("Books collected:", len(books_data))

        # Find next page
        next_page = soup.find(
            "li",
            class_="next"
        )

        if next_page:
            next_link = next_page.a["href"]
            url = urljoin(url, next_link)
        else:
            url = None

    # Create DataFrame
    df = pd.DataFrame(books_data)

    # Save CSV file
    df.to_csv(
        "books_dataset.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nWeb Scraping Completed!")
    print("Total books collected:", len(df))

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nDataset saved as books_dataset.csv")

except requests.exceptions.RequestException as e:
    print("\nWebsite Connection Error:", e)

except Exception as e:
    print("\nError:", e)

finally:
    session.close()