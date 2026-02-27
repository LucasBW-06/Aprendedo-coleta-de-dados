import requests
from bs4 import BeautifulSoup

url = "https://presidentes.an.gov.br/index.php/presidentes"
response = requests.get(url, timeout=20)

soup = BeautifulSoup(response.text, "html.parser")
print(soup)
nomes = []
for a in soup.select("table .texto a"):
    nome = a.get_text(strip=True)
    nomes.append(nome)

for n in nomes:
    print(n)