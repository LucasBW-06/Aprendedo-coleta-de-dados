import requests
from bs4 import BeautifulSoup

url = "https://brasilescola.uol.com.br/historiab/presidentes-do-brasil.htm"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

nomes = []
for a in soup.select("table tr td a"):
    nome = a.get_text(strip=True)
    nomes.append(nome)

for n in nomes:
    print(n)