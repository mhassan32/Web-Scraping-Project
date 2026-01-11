import requests
from bs4 import BeautifulSoup
import re
import mysql.connector


mysql_conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M HASSAN4567",
    database="Karachi"
)

cursor = mysql_conn.cursor()

url = "https://ypages.pk/lahore/cafes.htm"
response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

text = soup.get_text("\n")

name_pattern = re.compile(r'^[A-Z][A-Za-z &\-]+$', re.MULTILINE)
phone_pattern = re.compile(r'Tel:\s*([+\d\- ]+)')
email_pattern = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')

names = name_pattern.findall(text)
phones = phone_pattern.findall(text)
emails = email_pattern.findall(text)

count = 0
for i in range(min(10, len(names))):
    cafe_name = names[i]
    phone = phones[i] if i < len(phones) else None
    email = emails[i] if i < len(emails) else "N/A"


    cursor.execute(
        """
        INSERT INTO Four (cafe_name, phone, email)
        VALUES (%s, %s, %s)
        """,
        (cafe_name, phone, email)
    )

    count += 1

mysql_conn.commit()

print(f"✅ {count} cafes data successfully inserted into MySQL!")