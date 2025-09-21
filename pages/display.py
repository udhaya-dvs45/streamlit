import streamlit as st

st.title("Display Page")

# Access the stored name
if "name" in st.session_state:
    st.write(f"Hello, {st.session_state.name} 👋")
else:
    st.write("No name entered yet. Go to Input Page first.")
