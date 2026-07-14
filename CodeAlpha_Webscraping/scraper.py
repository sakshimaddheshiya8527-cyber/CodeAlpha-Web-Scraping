import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://quotes.toscrape.com/"

# Send request
response = requests.get(url)

# Check if website loaded successfully
if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    data = []

    for quote in quotes:

        text = quote.find("span", class_="text").text

        author = quote.find("small", class_="author").text

        tags = quote.find_all("a", class_="tag")

        tag_list = []

        for tag in tags:
            tag_list.append(tag.text)

        data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tag_list)
        })

    df = pd.DataFrame(data)

    df.to_csv("quotes.csv", index=False)

    print("="*40)
    print("✅ Data Scraped Successfully!")
    print("✅ File Saved as quotes.csv")
    print("="*40)

    print(df)

else:
    print("Website not found!")