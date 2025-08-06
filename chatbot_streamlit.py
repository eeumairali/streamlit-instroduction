import streamlit as st
from chatbot import chat_with_deepseek
# text input with stream
user_input = st.text_input("Enter your message:", key="user_input")

if st.button("Send"):
    response = chat_with_deepseek(user_input)
    st.write(response) # text output with steamlit
