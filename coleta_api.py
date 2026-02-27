import requests

url = "https://pokeapi.co/api/v2/pokemon/ditto"
response = requests.get(url)

if response.status_code == 200:
    dados = response.json()
    print(dados)