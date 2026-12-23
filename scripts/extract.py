import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    with open("data/users.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Data extracted successfully!")
    print("Total records:", len(data))

else:
    print("API request failed:", response.status_code)