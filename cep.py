import requests

def consultar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        response = requests.get(url)
        response.raise_for_status()  
        data = response.json()

        if "erro" in data:
            print("CEP não encontrado.")
        else:
            print(f"CEP: {data['cep']}")
            print(f"Logradouro: {data['logradouro']}")
            print(f"Bairro: {data['bairro']}")
            print(f"Cidade: {data['localidade']}")
            print(f"Estado: {data['uf']}")
    except requests.RequestException:
        print("Erro ao acessar a API ViaCEP.")
    except Exception as e:
        print(f"Erro inesperado: {e}")


cep_input = input("Digite o CEP (apenas números): ")


if cep_input.isdigit() and len(cep_input) == 8:
    consultar_cep(cep_input)
else:
    print("CEP inválido. Digite exatamente 8 números.")