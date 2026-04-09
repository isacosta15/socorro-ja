import requests

def buscar_postos(cidade):
    url = "https://apidadosabertos.saude.gov.br/cnes/estabelecimentos"

    params = {
        "municipio": cidade,
        "limit": 20
    }

    try:
        response = requests.get(url, params=params)

        if response.status_code != 200:
            return []

        data = response.json()

        resultados = []

        for item in data.get("estabelecimentos", []):
            if item.get("latitude") and item.get("longitude"):
                resultados.append({
                    "nome": item.get("nomeFantasia"),
                    "lat": float(item.get("latitude")),
                    "lon": float(item.get("longitude")),
                    "endereco": item.get("logradouro")
                })

        return resultados

    except:
        return []