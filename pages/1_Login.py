import streamlit as st

st.title("🔐 Login")

user = st.text_input("Usuário")
password = st.text_input("Senha", type="password")

if st.button("Entrar"):
    if user == "admin" and password == "123":
        st.session_state["auth"] = True
        st.success("Logado com sucesso")
    else:
        st.error("Credenciais inválidas")