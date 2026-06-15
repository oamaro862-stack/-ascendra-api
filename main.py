from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/buscar")
def buscar_negocios(nicho: str, ciudad: str, api_key: str, cantidad: int = 20):
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    params = {
        "query": f"{nicho} in {ciudad}",
        "key": api_key,
        "language": "es"
    }
    response = requests.get(url, params=params)
    data = response.json()

    resultados = []
    for place in data.get("results", [])[:cantidad]:
        resultados.append({
            "nombre": place.get("name"),
            "direccion": place.get("formatted_address"),
            "rating": place.get("rating"),
            "resenas": place.get("user_ratings_total"),
            "tiene_web": "website" in place,
            "place_id": place.get("place_id")
        })

    return {"resultados": resultados}

@app.get("/")
def root():
    return {"status": "Ascendra API funcionando"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
