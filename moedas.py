import requests
import json

moeda = str(input("Digite a moeda (ex: USD, EUR, BTC): ").upper())
url = f"https://economia.awesomeapi.com.br/last/{moeda}-BRL"

try:
    response = requests.get(url)
    response.raise_for_status()  
    data = response.json()
    cotacao_atual = data[moeda+'BRL']['ask']
    max = data[moeda+'BRL']['high']
    min = data[moeda+'BRL']['low']
    date = data[moeda+'BRL']['create_date']
    print(f"Cotacao atual: R$ {cotacao_atual}")
    print(f"Máxima: R$ {max}")
    print(f"Mínima: R$ {min}")
    print(f"Data: R$ {date}")

except requests.RequestException:
    print("MOeda invalida ou Erro ao acessar a API de cotações.")