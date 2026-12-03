import requests

websites = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.microsftcom"
]

for url in websites:
    try:
        response = requests.get(url,
timeout=5)

        print("Website:",url)
        print("Status Code:",
response.status_code)
        if response.status_code == 200:
             print("Status:UP")
        else:
             print("Status:DOWN")
    except requests.exceptions.RequestException:
       print("Website:",url)
       print("Status: Down")

       print("------------------") 
