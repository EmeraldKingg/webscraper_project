import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

books = soup.select('.product_pod')

data = []

for books in books:
    title = books.h3.a['title']
    price = books.select_one('.price_color').text
    stock = books.select_one('.instock.availability').text.strip()

    data.append({
        "Title": title,
        "Price": price,
        "Stock": stock
    })

df = pd.DataFrame(data)
df.to_csv("books.csv", index=False)

print("Scraping completed. Data saved to books.csv")