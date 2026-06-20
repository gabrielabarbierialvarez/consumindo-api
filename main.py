"""Revisão de Python aplicada ao consumo de uma API REST.

API usada: https://jsonplaceholder.typicode.com
Ela é pública e própria para estudos. POSTs são simulados: nada é salvo de verdade.
"""

from typing import Any

import requests


BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


def buscar_posts(limite: int = 5) -> list[dict[str, Any]]:
    """Faz um GET e devolve somente a quantidade solicitada de posts."""
    resposta = requests.get(f"{BASE_URL}/posts", timeout=TIMEOUT)
    resposta.raise_for_status()

    posts: list[dict[str, Any]] = resposta.json()
    return posts[:limite]


def buscar_post_por_id(post_id: int) -> dict[str, Any]:
    """Busca um recurso específico usando um parâmetro na URL."""
    resposta = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=TIMEOUT)
    resposta.raise_for_status()
    return resposta.json()


def buscar_posts_do_usuario(usuario_id: int) -> list[dict[str, Any]]:
    """Envia filtros como query parameters: /posts?userId=1."""
    parametros = {"userId": usuario_id}
    resposta = requests.get(
        f"{BASE_URL}/posts",
        params=parametros,
        timeout=TIMEOUT,
    )
    resposta.raise_for_status()
    return resposta.json()


def criar_post(titulo: str, conteudo: str, usuario_id: int) -> dict[str, Any]:
    """Envia dados em JSON usando POST (simulado pela API de estudos)."""
    novo_post = {
        "title": titulo,
        "body": conteudo,
        "userId": usuario_id,
    }
    resposta = requests.post(
        f"{BASE_URL}/posts",
        json=novo_post,
        timeout=TIMEOUT,
    )
    resposta.raise_for_status()
    return resposta.json()


def exibir_post(post: dict[str, Any]) -> None:
    """Acessa valores de um dicionário e os apresenta no terminal."""
    print(f"\nID: {post.get('id', 'sem ID')}")
    print(f"Usuário: {post.get('userId', 'desconhecido')}")
    print(f"Título: {post.get('title', 'sem título')}")
    print(f"Texto: {post.get('body', 'sem conteúdo')}")


def ler_inteiro(mensagem: str, minimo: int = 1) -> int:
    """Repete a leitura até receber um número inteiro válido."""
    while True:
        entrada = input(mensagem).strip()
        try:
            numero = int(entrada)
            if numero >= minimo:
                return numero
            print(f"Digite um número maior ou igual a {minimo}.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def mostrar_menu() -> None:
    print("\n=== Python + API REST ===")
    print("1 - Listar posts")
    print("2 - Buscar post pelo ID")
    print("3 - Filtrar posts por usuário")
    print("4 - Criar post (simulação)")
    print("0 - Sair")


def executar_opcao(opcao: str) -> bool:
    """Executa uma opção. Retorna False quando o programa deve encerrar."""
    if opcao == "0":
        return False

    if opcao == "1":
        limite = ler_inteiro("Quantos posts deseja exibir? ")
        for post in buscar_posts(limite):
            exibir_post(post)

    elif opcao == "2":
        post_id = ler_inteiro("ID do post: ")
        exibir_post(buscar_post_por_id(post_id))

    elif opcao == "3":
        usuario_id = ler_inteiro("ID do usuário: ")
        posts = buscar_posts_do_usuario(usuario_id)
        print(f"Foram encontrados {len(posts)} posts.")
        for post in posts:
            exibir_post(post)

    elif opcao == "4":
        titulo = input("Título: ").strip()
        conteudo = input("Conteúdo: ").strip()
        usuario_id = ler_inteiro("ID do usuário: ")
        post_criado = criar_post(titulo, conteudo, usuario_id)
        print("A API respondeu com o seguinte objeto:")
        exibir_post(post_criado)

    else:
        print("Opção inexistente.")

    return True


def main() -> None:
    continuar = True
    while continuar:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()
        try:
            continuar = executar_opcao(opcao)
        except requests.Timeout:
            print("A API demorou demais para responder. Tente novamente.")
        except requests.ConnectionError:
            print("Não foi possível conectar. Verifique sua internet.")
        except requests.HTTPError as erro:
            status = erro.response.status_code if erro.response else "desconhecido"
            print(f"A API retornou um erro HTTP ({status}).")
        except requests.RequestException as erro:
            print(f"Falha inesperada na requisição: {erro}")

    print("Programa encerrado.")


if __name__ == "__main__":
    main()
