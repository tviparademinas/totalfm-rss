import requests
from bs4 import BeautifulSoup
from datetime import datetime

URL = "https://www.totalfm.com.br/"

PALAVRAS = ["Pará de Minas", "Para de Minas", "Itaúna", "Divinópolis"]

def filtrar(texto):
    return any(p.lower() in texto.lower() for p in PALAVRAS)

res = requests.get(URL)
soup = BeautifulSoup(res.text, "html.parser")

items = []

for a in soup.find_all("a"):
    titulo = a.get_text(strip=True)
    link = a.get("href")

    if titulo and link and filtrar(titulo):
        items.append((titulo, link))

items = list(dict.fromkeys(items))[:20]

rss = f'''<rss version="2.0">
<channel>
<title>Total FM - Região</title>
<link>{URL}</link>
<description>Pará de Minas e região</description>
'''

for titulo, link in items:
    rss += f'''
<item>
<title>{titulo}</title>
<link>{link}</link>
<description>{titulo}</description>
<pubDate>{datetime.now()}</pubDate>
</item>
'''

rss += "</channel></rss>"

with open("rss.xml", "w", encoding="utf-8") as f:
    f.write(rss)
