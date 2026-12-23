
import os
import requests
from dotenv import load_dotenv

# 1. Carrega as variáveis do .env
load_dotenv()

# 2. Recupera a chave da API
api_key = os.getenv("API_FOOTBALL_KEY")

if not api_key:
    raise ValueError("Chave da API não encontrada!")

# 3. Autenticação
headers = {
    "x-apisports-key": api_key
}

# 4. Endpoint de estatísticas dos jogadores
url = "https://v3.football.api-sports.io/players"

# 5. Parâmetros da consulta
params = {
    "team": 133,
    "season": 2024,
    "page": 1
}

# 6. Faz a requisição
response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=30
)

response.raise_for_status()

# 7. Converte a resposta para Python
dados = response.json()

# 8. Verifica erros retornados pela API
if dados["errors"]:
    print("Erros da API:", dados["errors"])

elif not dados["response"]:
    print("Nenhuma estatística encontrada para o Vasco.")

else:
    print("\n=== ESTATÍSTICAS DOS JOGADORES DO VASCO ===\n")

    print("Temporada:", params["season"])
    print("Página:", dados["paging"]["current"])
    print("Total de páginas:", dados["paging"]["total"])
    print("Jogadores nesta página:", len(dados["response"]))

    for item in dados["response"]:

        jogador = item["player"]

        # Um jogador pode ter estatísticas em mais de uma competição
        for estatistica in item["statistics"]:

            liga = estatistica.get("league", {})
            jogos = estatistica.get("games", {})
            gols = estatistica.get("goals", {})
            passes = estatistica.get("passes", {})
            desarmes = estatistica.get("tackles", {})

            print(f"\nJogador: {jogador['name']}")
            print(f"ID: {jogador['id']}")
            print(f"Competição: {liga.get('name')}")
            print(f"Jogos: {jogos.get('appearences')}")
            print(f"Minutos: {jogos.get('minutes')}")
            print(f"Gols: {gols.get('total')}")
            print(f"Assistências: {gols.get('assists')}")
            print(f"Passes: {passes.get('total')}")
            print(f"Desarmes: {desarmes.get('total')}")
            print("-" * 40)
