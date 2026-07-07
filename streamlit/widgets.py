import streamlit as st


st.title("Streamlit text widgets example")

age = st.slider("Select your age:", 0, 120, 25)
st.write(f"You are {age} years old.")

if age < 18:
    st.write("You are a minor.")
else:

    name = st.text_input("Enter your name:", "Manas")
    st.write(f"Hello, {name}!")


uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:
    st.write("File uploaded:", uploaded_file.name)    