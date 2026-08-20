import asyncio

import aiohttp
from bs4 import BeautifulSoup


URL = "https://havokkmorands.github.io/movie-catalog/"


async def buscar_filmes():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(URL) as response:
            html = await response.text()

    soup = BeautifulSoup(html, "html.parser")

    filmes = []

    for filme in soup.select("article"):
        titulo = filme.select_one("h2")

        if titulo:
            filmes.append(
                titulo.get_text(strip=True)
            )

    return filmes


async def main():
    filmes = await buscar_filmes()

    print("CATÁLOGO DE FILMES")
    print("-" * 50)

    for numero, filme in enumerate(filmes, start=1):
        print(f"{numero}. {filme}")

    print("-" * 50)

    print("\nANÁLISE DOS DADOS")
    print("-" * 50)
    print(f"Total de filmes encontrados: {len(filmes)}")

    if filmes:
        print(f"Primeiro filme: {filmes[0]}")
        print(f"Último filme: {filmes[-1]}")

    print("-" * 50)


asyncio.run(main())