# pip install requests

import requests

url = "https://www.sharesansar.com/live-trading"

response = requests.get(url)


print(response.status_code)


# BeautifulSoup
# pip install beautifulsoup4
from bs4 import BeautifulSoup

soup = BeautifulSoup(response.text, "html.parser")
print(soup.title.text)

table_id = "headFixed"


def get_table_data_from_tag(table):
    parsed_data = []
    rows = table.find_all("tr")

    for row in rows:
        column = row.find_all(["td", "th"])
        data = [col.get_text(strip=True) for col in column]
        parsed_data.append(data)
    return parsed_data


table = soup.find("table", {"id": table_id})
parsed_data = get_table_data_from_tag(table)
for row in parsed_data:
    print(row)
