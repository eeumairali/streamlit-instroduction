import streamlit as st
from chatbot import chat_with_deepseek
from data_storing_loading import load_chat_history, save_chat_history
# text input with stream
user_input = st.text_input("Enter your message:", key="user_input")



if st.button("Send"):
    response = chat_with_deepseek(user_input)
    chat_history = load_chat_history()
    chat_history.append({"user": user_input, "bot": response})
    save_chat_history(chat_history)
new = ""
for entry in chat_history:
    new += f"User: {entry['user']}\nBot: {entry['bot']}\n\n"
st.text_area("Chat History", value=new, height=300)
