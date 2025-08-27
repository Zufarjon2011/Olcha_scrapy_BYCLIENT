import requests
from bs4 import BeautifulSoup as BS

category_page = input("Enter number: ")
URL = "https://olcha.uz/ru/category/telefony-gadzhety-aksessuary/telefony?page="
URL += category_page

html = requests.get(URL).text
soup = BS(html, "html.parser")
block = soup.find_all("div", class_="product-card")
for outer_info in block:
    title = outer_info.find("div", class_="product-card__brand-name").get_text(strip=True)
    price = outer_info.find("div", class_="price__main").get_text(strip=True)
    price_for_credit = outer_info.find("div", class_="price__credit").get_text(strip=True)
    link = outer_info.find("a", class_="product-card__link").get("href")

    final_link = f"https://olcha.uz{link}"
    inside_producct = requests.get(final_link).text
    soup2 = BS(inside_producct, "html.parser")
    block2 = soup2.find_all("div", class_="product-description__text")
    for inside in block2:
        description = inside.find("p").get_text(strip=True)