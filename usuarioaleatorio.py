import requests

url = "https://randomuser.me/api/"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    user = data['results'][0]
    
    nome = user['name']['first'] + ' ' + user['name']['last']
    genero = user['gender']
    email = user['email']
    pais = user['location']['country']

    print(f"Nome: {nome}")
    print(f"Gênero: {genero}")
    print(f"Email: {email}")
    print(f"País: {pais}")
else:
    print("Erro ao acessar a API.")