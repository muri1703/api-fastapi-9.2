from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"mensagem": "Hello FastAPI 🚀"}

@app.get("/livros")
def listar_livros():
    return [
        {"id": 1, "titulo": "Dom Casmurro"},
        {"id": 2, "titulo": "Berserk"}
    ]