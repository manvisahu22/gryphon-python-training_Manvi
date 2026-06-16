from urllib.request import urlopen
import json

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = urlopen(url)
    users = json.loads(response.read())

    for user in users:
        if user["address"]["city"] == "Gwenborough":
            print("Name :", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print("-" * 30)

except Exception as e:
    print("Error:", e)