tamanho = int(input("Digite o tamanho da senha: "))

import random
import string

def gerar_senha(tamanho):
    letras = [c for c in string.ascii_letters]
    numeros = [c for c in string.digits]
    simbolos = [c for c in string.punctuation]
    senha = str(random.choice(numeros))
    senha = senha + str(random.choice(simbolos))
    senha = senha + (str(random.choice(letras))).upper()
    senha = senha + (str(random.choice(letras))).lower()
    for i in range(tamanho-4):
        senha = senha + str(random.choice(letras + numeros + simbolos))
        
    print("Sua senha:",senha)

gerar_senha(tamanho)