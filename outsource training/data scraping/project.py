import requests
from bs4 import BeautifulSoup
import json
url="https://quotes.toscrape.com/"
response=requests.get(url)
soup=BeautifulSoup(response.text,"html.parser")
quotes=soup.findAll("span",class_="text")
authors=soup.findAll("small",class_="author")

for quote,author in zip(quotes,authors):
    print(f"Quote: {quote.text}")
    print(f"Author: {author.text}")
data=[]
for quote,auhtor in zip(quotes,authors):
    data.append({
        "quote":quote.text,
        "author":author.text
    })
with open ("quotes.json","w") as f:
    json.dump(data,f,indent=4)
print("data saved")