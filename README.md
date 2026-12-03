
# Consulta e Filtragem de Usuários via API

## Sobre o projeto

Este projeto consiste em uma automação desenvolvida em Python que consulta uma API pública, filtra usuários com base no domínio do e-mail e exporta os resultados para um arquivo CSV.

O objetivo foi praticar o consumo de APIs e a manipulação de dados utilizando Python.

## Tecnologias utilizadas

- Python
- Requests
- CSV
- JSON

## Funcionalidades

- Consulta de usuários através de uma API REST.
- Tratamento de erros com `try/except`.
- Controle de tempo de espera com `timeout`.
- Verificação de respostas HTTP com `raise_for_status()`.
- Filtragem de usuários cujo e-mail termina em `.biz`.
- Exportação dos resultados para um arquivo CSV.

## Como executar

**1. Clone o repositório:**

```bash
git clone (https://github.com/LuizVictorCaetano/consulta-usuarios-api)
```

**2. Instale a biblioteca Requests:**

```bash
pip install requests
```

**3. Execute o projeto:**

```bash
python main.py
```

O arquivo CSV será gerado dentro da pasta `output`.

## API utilizada

[JSONPlaceholder](https://jsonplaceholder.typicode.com/users)

## Aprendizados

Com este projeto, pratiquei:

- Consumo de APIs utilizando Python.
- Manipulação de dados JSON.
- Estruturas de repetição e condicionais.
- Tratamento de exceções.
- Criação e escrita de arquivos CSV.
