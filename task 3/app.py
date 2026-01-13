# Customer Support Chatbot using Dialogflow

import streamlit as st
from google.cloud import dialogflow_v2 as dialogflow
import uuid
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "key.json"

PROJECT_ID = "customer-support--wdhb"

def detect_intent(user_message):

    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())

    session_client = dialogflow.SessionsClient()
    session = session_client.session_path(
        PROJECT_ID, st.session_state.session_id
    )

    text_input = dialogflow.TextInput(text=user_message, language_code="en")
    query_input = dialogflow.QueryInput(text=text_input)

    response = session_client.detect_intent(
        request={"session": session, "query_input": query_input}
    )

    return response.query_result.fulfillment_text

if st.button("Reset Chat"):
    st.session_state.clear()

st.title("Customer Support Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message here...")
    send_button = st.form_submit_button("Send")

if send_button and user_input:
    st.session_state.messages.append(("You", user_input))
    bot_reply = detect_intent(user_input)
    st.session_state.messages.append(("Bot", bot_reply))

for sender, message in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**{sender}:** {message}")
    else:
        st.markdown(f"**{sender}:** {message}")
