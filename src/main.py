import requests
import csv

lista = []

try:
    repostas = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10    
    )
    
    repostas.raise_for_status()

    dados = repostas.json()

    for resposta in dados:
        
        email = resposta['email']
        name = resposta['name']

        if email.endswith('.biz'):

            lista.append([name, email])

    with open("output/dados.csv", "w", encoding="utf-8") as arq:
        escritor = csv.writer(arq)
        escritor.writerows(lista)
            
except requests.exceptions.Timeout:
    print('expirou o tempo!')
except requests.exceptions.RequestException as e:
    print(f'erro: {e}')
