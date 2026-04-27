import requests
from bs4 import BeautifulSoup

# Section 1
# Changed: URL updated to new website (Books to Scrape)
URL = "https://books.toscrape.com/"
page = requests.get(URL)
#print("\n***Page***")
#print(page.text)
#print("***E
ND***")

# Section 2
soup = BeautifulSoup(page.content, "html.parser")
#print ("\n***Soup***")
#print(soup)
#print("***END***")

# Section 3
# Changed: Books are inside <ol class="row"> instead of id="ResultsContainer"
results = soup.find("ol", class_="row")
#print ("\n***results***")
#print(results.prettify())
#print("***END***")

# Section 4
print ("\n***Book Element***")
# Changed: Each book is stored in <article class="product_pod">
book_elements = results.find_all("article", class_="product_pod")
for book in book_elements:
    # Changed: Title is inside <h3> → <a> → title attribute
    title_element = book.find("h3").find("a")
    # Changed: No company → replaced with price
    price_element = book.find("p", class_="price_color")
    # Changed: No location → replaced with availability
    availability_element = book.find("p", class_="instock availability")
    # Print raw HTML
    print(title_element)
    print(price_element)
    print(availability_element)
    print()
    # Print text (without strip)
    print(title_element["title"])   # Changed: get title attribute instead of .text
    print(price_element.text)
    print(availability_element.text)
    print()
    # Print clean text
    print(title_element["title"].strip())
    print(price_element.text.strip())
    print(availability_element.t
ext.strip())
    print()
print("***END***")

# Section 5
print ("\n***Cheap Books (< £20)***")
# Changed: Replace "Python jobs filter" with price filter
cheap_books = []
for book in book_elements:
    price_text = book.find("p", class_="price_color").text
    price = float(price_text.replace("£", ""))
    # CHANGED: Filter books cheaper than £20
    if price < 20:
        cheap_books.append(book)
print("Number of cheap books:", len(cheap_books))
for book in cheap_books:
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text.strip()
    availability = book.find("p", class_="instock availability").text.strip()
    print(title)
    print
(price)
    print(availability)
    print()
print("***END***")

# Section 6
# Additional Function: Calculate Average Book Price
def calculate_average_price(book_list):
    prices = []
    for book in book_list:
        price_text = book.find("p", class_="price_color").text
        price = float(price_text.replace("£", ""))
        prices.append(price)
    if prices:
        return sum(prices) / len(prices)
    return 0
print("\n***Average Book Price***")
average_price = calculate_average_price(book_elements)
print(f"Average price of books: £{average_price:.2f}")
print("***END***")
