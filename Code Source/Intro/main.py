from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

# On vient déjà créé une API qui :
# Reçoit des requêtes HTTP sur les chemins / et /items/{item_id}.
# Les deux chemins acceptent des opérations GET (également connues sous le nom de méthodes HTTP).
# Le chemin /items/{item_id} a un paramètre de chemin item_id qui doit être un int.
# Le chemin /items/{item_id} a un paramètre de requête optionnel q de type str
