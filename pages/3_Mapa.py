import requests

def obter_coordenadas(cidade):
    if not cidade:
        return None, None

    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": cidade,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "app-saude-streamlit"  # OBRIGATÓRIO
    }

    try:
        response = requests.get(url, params=params, headers=headers)

        # 🔴 Verifica se deu erro na requisição
        if response.status_code != 200:
            return None, None

        # 🔴 Verifica se veio vazio
        if not response.text.strip():
            return None, None

        data = response.json()

        if not data:
            return None, None

        lat = float(data[0]["lat"])
        lon = float(data[0]["lon"])

        return lat, lon

    except requests.exceptions.JSONDecodeError:
        return None, None

    except Exception:
        return None, None