import streamlit as st
import pandas as pd
import requests
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Socorro Já!", layout="wide")

# -----------------------------
# ESTILO
# -----------------------------
st.markdown("""
<style>
.main-title {
    font-size: 42px;
    color: #007BFF;
    text-align: center;
    font-weight: bold;
    animation: fadeIn 1s ease-in;
}

.card {
    background: white;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
    transition: 0.3s;
}
.card:hover {
    transform: scale(1.02);
}

@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SESSION
# -----------------------------
if "favorites" not in st.session_state:
    st.session_state.favorites = []

# -----------------------------
# FUNÇÃO CEP
# -----------------------------
def buscar_cep(cep):
    try:
        url = f"https://viacep.com.br/ws/{cep}/json/"
        response = requests.get(url).json()
        return response
    except:
        return None

# -----------------------------
# DADOS SIMULADOS
# -----------------------------
data = [
    {"name": "Hospital Central", "lat": -23.5505, "lon": -46.6333, "address": "Centro - SP", "hours": "24h", "specialties": "Emergency"},
    {"name": "Clínica Vida", "lat": -23.556, "lon": -46.639, "address": "Osasco", "hours": "08h - 18h", "specialties": "General"},
    {"name": "UBS Saúde+", "lat": -23.548, "lon": -46.635, "address": "Vila Yara", "hours": "07h - 17h", "specialties": "Pediatrics"}
]

df = pd.DataFrame(data)

# -----------------------------
# TÍTULO
# -----------------------------
st.markdown('<div class="main-title">Socorro Já!</div>', unsafe_allow_html=True)
st.write("Find healthcare centers quickly using location or ZIP code")

# -----------------------------
# BUSCA CEP
# -----------------------------
cep = st.text_input("Enter ZIP Code (CEP)")

location_text = ""

if st.button("Search by CEP"):
    dados = buscar_cep(cep)
    if dados and "erro" not in dados:
        location_text = dados["localidade"]
        st.success(f"Location found: {dados['localidade']} - {dados['uf']}")
    else:
        st.error("Invalid CEP")

# -----------------------------
# MAPA
# -----------------------------
st.subheader("Map")

# posição padrão
lat, lon = -23.5505, -46.6333

m = folium.Map(location=[lat, lon], zoom_start=12)

for i, row in df.iterrows():
    folium.Marker(
        [row["lat"], row["lon"]],
        popup=row["name"],
        tooltip=row["name"]
    ).add_to(m)

st_folium(m, width=700, height=400)

# -----------------------------
# LISTA
# -----------------------------
st.subheader("Nearby Locations")

for i, row in df.iterrows():
    st.markdown(f"""
    <div class="card">
        <b>{row['name']}</b><br>
        📍 {row['address']}<br>
        ⏰ {row['hours']}<br>
        🩺 {row['specialties']}
    </div>
    """, unsafe_allow_html=True)

    if st.button(f"❤️ Favorite {row['name']}", key=i):
        st.session_state.favorites.append(row["name"])
        st.success("Added!")

# -----------------------------
# FAVORITOS
# -----------------------------
st.subheader("❤️ Favorites")

if st.session_state.favorites:
    for fav in st.session_state.favorites:
        st.write("✔", fav)
else:
    st.write("No favorites yet.")