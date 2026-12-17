import streamlit as st

st.title("Lista zadań")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

with st.form("add", clear_on_submit=True):
    text = st.text_input("Co masz do zrobienia?")
    if st.form_submit_button("Dodaj") and text.strip():
        st.session_state.tasks.append(text.strip())

for i, task in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([4, 1])
    col1.write(task)
    if col2.button("Usuń", key=f"del_{i}"):
        st.session_state.tasks.pop(i)
        st.rerun()
