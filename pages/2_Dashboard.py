import streamlit as st

if not st.session_state.get("auth"):
    st.warning("Faça login primeiro")
    st.stop()

st.title("📊 Dashboard")

st.metric("Postos cadastrados", 4)
st.metric("Usuário", "Admin")