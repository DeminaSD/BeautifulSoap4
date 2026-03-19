import requests
from bs4 import BeautifulSoup
import lxml

KEYWORDS = ['postgresql', 'почему', 'web', 'python']

url = 'https://habr.com/ru/articles/'
response = requests.get(url)
soup = BeautifulSoup(markup=response.text, features='lxml') #создали дерево

dates = []
headers = []
links = []

articles = soup.find_all(name = 'article') #ищем элементы по тэгу 'article'
for article in articles:
    dates.append(article.find(name='time')['datetime']) #дата - в тэге 'time', аттрибуте 'datetetime'
    headers.append(article.find(name = 'h2', attrs={'class':'tm-title tm-title_h2'}).find(name='span').text) #тэг 'h2', подтэг 'span'
    links.append('https://habr.com/'+article.find(name = 'h2', attrs={'class':'tm-title tm-title_h2'}).find(name='a')['href']) #тэг h2, подтэг 'a', атр. 'href'
    
# print(dates)
# print(headers)
# print(links)

date_header_link = list(zip(dates,headers,links))
# print(date_header_link)

for elem in date_header_link:
    for keyword in KEYWORDS:
        if elem[1].lower().count(keyword)>0:
            print(elem)