from fastapi import FastAPI
from pydantic import BaseModel
from enum import Enum

class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


#Créer uen instance de la classe FastAPI
# l'instance sera la pount principal d'interactin de la classe FastAPI
app = FastAPI() #FastAPI est une classe qui hérite directmenet de Starlette

# Déclarez le body en utilisant les types Python standard, grâce à Pydantic
class Item(BaseModel):
    name: str
    price: float
    is_offer: str | None = None

#Un chemin = endpoint ou route . Exemple : /items/{item_id} , /, /items est un chemin ou endpoint


@app.get("/") #Décorateur de chemin d'accès avec la méthode HTTP GET
def read_root(): #  Cette fonction sera appellé par FastAPI chaque fois qu'il recevra une requete vers l'URL / avec la méthode GET
    return {"Hello": "World"} #Retourner le contenu

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

# On vient déjà créé une API qui :
# Reçoit des requêtes HTTP sur les chemins / et /items/{item_id}.
# Les deux chemins acceptent des opérations GET (également connues sous le nom de méthodes HTTP).
# Le chemin /items/{item_id} a un paramètre de chemin item_id qui doit être un int.
# Le chemin /items/{item_id} a un paramètre de requête optionnel q de type str


# Modifier pour recevoir un body depuis une requête PUT
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}


# Récapitulatif
# Importez FastAPI.
# Créez une instance app.
# Écrivez un décorateur de chemin d’accès avec des décorateurs comme @app.get("/").
# Définissez une fonction de chemin d’accès ; par exemple, def root(): ....
# Exécutez le serveur de développement avec la commande fastapi dev.
# Déployez éventuellement votre application avec fastapi deploy.

# ----------------------------

# Nous ne pouvons pas redéfinir un chemin d'accès :
# Le premier sera toujours utilisé puisque le chemin correspond en premier

# Valeurs prédéfinies
# Si nous avons un chemin d'accès qui reçoit un paramètre de chemin, mais que nous voulons que les valeurs possibles de ce paramètre de chemin soient prédéfinies, nous pouvons utiliser une Enum Python standard

# Créer une classe Enum
# Importez Enum et créez une sous-classe qui hérite de str et de Enum

# En héritant de str, la documentation de l'API saura que les valeurs doivent être de type string et pourra donc s'afficher correctement

# Créez ensuite des attributs de classe avec des valeurs fixes, qui seront les valeurs valides disponibles :

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet: #Comprarer les membres d'énumération
        return {"model_name": model_name, "message": "Deep Learning FTW!"} #Retourner les mmebres d'énumération

    if model_name.value == "lenet": #Obtenur la valeur de l'énumération
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}

# alexnet, resnet et  lenet sont juste des noms des modèles de Machine Learning

# Récapitulatif
# Avec FastAPI, en utilisant des déclarations de type Python courtes, intuitives et standard, vous obtenez :

# -Support de l'éditeur : vérifications d'erreurs, autocomplétion, etc.
# -Données « parsing »
# -Validation de données
# -Annotations d'API et documentation automatique
# Et vous n'avez besoin de les déclarer qu'une seule fois.
# C'est probablement l'avantage visible principal de FastAPI comparé aux autres frameworks (outre les performances pures).


# -------------------------------------------------









