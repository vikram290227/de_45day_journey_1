import requests

url = "https://api.github.com/users/vikram290227"

response = requests.get(url)
print("Status code:", response.status_code)
print("JSON response:")
print(response.json())
