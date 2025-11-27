import csv
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
o=webdriver.ChromeOptions()
o.add_argument('--headless')
o.add_argument('--disable-gpu')
o.add_argument('--no-sandbox')
o.add_argument('--disable-dev-shm-usage')
u=webdriver.Chrome(options=o)
search=input("Enter the product to be searched on Amazon: ")
u.get('https://www.amazon.in/s?k='+search)
page = BeautifulSoup(u.page_source, 'html.parser')
results = page.find_all('div', {'data-component-type': 's-search-result'})
for item in results:
    title = item.h2.text.strip()
    try:
        price_whole = item.find('span', {'class': 'a-price-whole'}).text.replace(',', '').strip()
        price_fraction = item.find('span', {'class': 'a-price-fraction'}).text.strip()
        price = float(price_whole + '.' + price_fraction)
    except AttributeError:
        price = None
    try:
        rating = item.find('span', {'class': 'a-icon-alt'}).text.split()[0].strip()
        rating = float(rating)
    except (AttributeError, ValueError):
        rating = None
    with open('amazon_products.csv', mode='a+', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([title, price if price is not None else 'N/A', rating if rating is not None else 'N/A'])
u.quit()