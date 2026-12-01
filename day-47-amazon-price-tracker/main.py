import os
import requests
import smtplib
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

SMTP_ADDRESS = os.environ["SMTP_ADDRESS"]
MY_EMAIL = os.environ["SENDER_EMAIL"]
MY_PASSWORD = os.environ["SENDER_EMAIL_PASSWORD"]
RECIPIENT_MAIL = os.environ["RECIPIENT_MAIL"]

URL= os.environ["PRODUCT_URL"]

TARGET_PRICE = int(os.environ["TARGET_PRICE"])
CURRENCY_SYMBOL = os.environ["CURRENCY_SYMBOL"]

headers = {
    "Accept-Language": "en-IN,en-GB;q=0.9,en-US;q=0.8,en;q=0.7",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/158.0.0.0 Safari/537.36"
}

response = requests.get(url=URL, headers=headers)

amazon_webpage = response.text

soup = BeautifulSoup(amazon_webpage, "html.parser")

product_name = " ".join((soup.find(name="span", id="productTitle", class_="a-size-large product-title-word-break").getText()).split())

print(product_name)

product_price = soup.find(name="span", class_="a-price-whole").getText()
product_price = product_price.replace(",","")
print(product_price)

if "," not in product_price:
    product_price = float(product_price)
else:
    product_price = product_price.replace(",","")
    product_price = float(product_price)

if TARGET_PRICE > product_price:
    with smtplib.SMTP(SMTP_ADDRESS) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=RECIPIENT_MAIL,
            msg=f"Subject:Amazon Price Alert!\n\n"
                f"{product_name} is now {CURRENCY_SYMBOL}{product_price}\n"
                f"{URL}".encode()
        )
        print("Mail Sent")

