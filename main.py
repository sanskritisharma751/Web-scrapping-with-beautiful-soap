from flask import Flask, send_file
from bs4 import BeautifulSoup
import requests

#app = Flask(__name__)

#@app.route('/')
#def index():
#    return send_file('website.html')

#if __name__ == '__main__':
#    app.run(host='0.0.0.0', port=5000)

with open("website.html", "r") as file:
    contents = file.read()

soup = BeautifulSoup(contents, 'html.parser')
print(soup.find_all("p"))

response = requests.get("https://news.ycombinator.com/news")
yc_web_page = response.text
soup = BeautifulSoup(yc_web_page, "html.parser")
print(soup.title)
all_links=soup.find_all('a')

for links in all_links:
     href=links.get('href')
     if href and isinstance(href,str) and href.startswith("https"):
        print(href)
        break

