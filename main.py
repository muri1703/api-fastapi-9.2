from fastapi import FastAPI

app = FastAPI()

livros = [
    {
        "id": 1,
        "titulo": "Dom Casmurro"
    },
    {
        "id": 2,
        "titulo": "Berserk"
    }
]

@app.get("/")
def home():
    return {
        "mensagem": "API FastAPI funcionando"
    }

# GET
@app.get("/livros")
def listar_livros():
    return livros

# POST
@app.post("/livros")
def adicionar_livro(novo_livro: dict):
    livros.append(novo_livro)

    return {
        "mensagem": "Livro adicionado",
        "livro": novo_livro
    }

# PUT
@app.put("/livros/{id}")
def atualizar_livro(id: int, dados: dict):

    for livro in livros:
        if livro["id"] == id:
            livro["titulo"] = dados["titulo"]

            return {
                "mensagem": "Livro atualizado",
                "livro": livro
            }

    return {
        "erro": "Livro não encontrado"
    }

# DELETE
@app.delete("/livros/{id}")
def deletar_livro(id: int):

    for livro in livros:
        if livro["id"] == id:
            livros.remove(livro)

            return {
                "mensagem": "Livro removido"
            }

    return {
        "erro": "Livro não encontrado"
    }