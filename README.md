# Python consumindo uma API REST

Projeto de estudo que revisa fundamentos de Python enquanto consome a API pública
JSONPlaceholder.

## Preparação

No PowerShell, entre nesta pasta e crie um ambiente virtual:

```powershell
cd consumindo_api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Se o PowerShell bloquear a ativação, você também pode executar diretamente:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## O que observar no código

1. **Constantes:** `BASE_URL` e `TIMEOUT` centralizam configurações.
2. **Funções:** cada operação tem uma responsabilidade.
3. **Tipos:** `int`, `str`, `list` e `dict` aparecem também nas type hints.
4. **Coleções:** a resposta JSON vira listas e dicionários de Python.
5. **Laços e condições:** o menu usa `while`, `for`, `if` e `elif`.
6. **Exceções:** erros de entrada, conexão, timeout e HTTP são tratados.
7. **HTTP:** o projeto pratica GET, POST, URL, query parameters e status HTTP.

## Conceitos essenciais de API

- **Endpoint:** endereço de um recurso, como `/posts/1`.
- **Método HTTP:** ação desejada, como GET para consultar e POST para criar.
- **Query parameter:** filtro enviado depois de `?`, como `?userId=1`.
- **JSON:** formato dos dados trocados com a API.
- **Status HTTP:** resultado da requisição; 2xx indica sucesso, 4xx erro do cliente
  e 5xx erro do servidor.
- **Timeout:** limite de espera, necessário para o programa não ficar travado.

## Exercícios sugeridos

1. Adicione uma opção que consulte `/users` e mostre nome e e-mail.
2. Não permita título ou conteúdo vazio antes de executar o POST.
3. Busque `/comments?postId=1` e conte os comentários.
4. Salve uma resposta em um arquivo `.json` usando o módulo `json`.
5. Implemente `atualizar_post()` com PUT e `excluir_post()` com DELETE.
6. Separe as funções da API em um arquivo `api.py` e importe-as em `main.py`.

> O JSONPlaceholder simula alterações. POST, PUT e DELETE retornam respostas de
> sucesso, mas não persistem os dados no servidor.
