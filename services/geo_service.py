import requests

def obter_coordenadas(cidade):
    url = f"https://nominatim.openstreetmap.org/search?city={cidade}&format=json"
    response = requests.get(url).json()

    if response:
        return float(response[0]["lat"]), float(response[0]["lon"])
    
    return None, None