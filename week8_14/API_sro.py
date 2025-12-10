import requests

api_key ="fc47b9c2c02f495e8680d54a421b9ed2"
url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"

response = requests.get(url)
if response.status_code == 200:
    articles = response.json()["articles"]
    for article in articles:
        print(article['title'])
else:
    print("Сұрау сәтсіз болды")

