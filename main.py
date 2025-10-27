from flask import Flask, send_file
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/')
def index():
    return send_file('website.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


with open("website.html", "r") as file:
    contents = file.read()

soup = BeautifulSoup(contents, 'html.parser')
print(soup.title)