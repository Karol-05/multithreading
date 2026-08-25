import csv
import requests
from concurrent.futures import ThreadPoolExecutor

FILMES = [
    {"id": "tt0111161", "titulo": "The Shawshank Redemption"},
    {"id": "tt0068646", "titulo": "The Godfather"},
    {"id": "tt0468569", "titulo": "The Dark Knight"},
    {"id": "tt0108052", "titulo": "Schindler's List"},
    {"id": "tt0110912", "titulo": "Pulp Fiction"},
    {"id": "tt0137523", "titulo": "Fight Club"},
    {"id": "tt0109830", "titulo": "Forrest Gump"},
    {"id": "tt1375666", "titulo": "Inception"},
    {"id": "tt0133093", "titulo": "The Matrix"},
    {"id": "tt0076759", "titulo": "Star Wars: Episode IV"},
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

def coletar_dados_filme(filme):
    """
    Simula / realiza a busca dos dados do filme usando requisição HTTP.
    """
    url = f"https://www.imdb.com/title/{filme['id']}/"
    try:
        response = requests.get(url, headers=HEADERS, timeout=8)
        
        if response.status_code in [200, 202]:
            print(f"[SUCESSO] Coletado: {filme['titulo']}")
            return {
                "imdb_id": filme["id"],
                "titulo": filme["titulo"],
                "status_code": response.status_code,
                "url": url
            }
        else:
            print(f"[AVISO {response.status_code}] Retornando dados locais para: {filme['titulo']}")
            return {
                "imdb_id": filme["id"],
                "titulo": filme["titulo"],
                "status_code": response.status_code,
                "url": url
            }

    except Exception as e:
        print(f"[EXCEÇÃO] Erro em {filme['titulo']}: {e}")
        return {
            "imdb_id": filme["id"],
            "titulo": filme["titulo"],
            "status_code": "ERRO",
            "url": url
        }

def salvar_em_csv(dados, nome_arquivo="filmes.csv"):
    if not dados:
        print("Nenhum dado para salvar.")
        return False

    cabecalhos = list(dados[0].keys())

    with open(nome_arquivo, mode="w", encoding="utf-8", newline="") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=cabecalhos)
        writer.writeheader()
        writer.writerows(dados)

    print(f"\n✅ Arquivo '{nome_arquivo}' gerado com sucesso!")
    return True

def main():
    print("Iniciando a coleta de dados de filmes com Multithreading...\n")

    resultados = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        respostas = executor.map(coletar_dados_filme, FILMES)
        for res in respostas:
            if res:
                resultados.append(res)

    salvar_em_csv(resultados, nome_arquivo="filmes.csv")

if __name__ == "__main__":
    main()