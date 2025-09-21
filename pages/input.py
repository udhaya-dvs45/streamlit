import streamlit as st

st.title("Input Page")

# Store user input in session state
st.session_state.name = st.text_input("Enter your name:")
