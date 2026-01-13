import streamlit as st
from google.cloud import dialogflow_v2 as dialogflow
from google.oauth2 import service_account
import uuid

# -----------------------
# 1. Dialogflow setup
# -----------------------
credentials = service_account.Credentials.from_service_account_file(
    "key.json"  # Make sure your key.json is in the same folder
)
session_client = dialogflow.SessionsClient(credentials=credentials)
PROJECT_ID = "customer-support--wdhb"  # Replace with your Dialogflow project ID

# -----------------------
# 2. Detect intent function
# -----------------------
def detect_intent(user_message):
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())

    session = session_client.session_path(PROJECT_ID, st.session_state.session_id)
    text_input = dialogflow.TextInput(text=user_message, language_code="en")
    query_input = dialogflow.QueryInput(text=text_input)
    response = session_client.detect_intent(
        request={"session": session, "query_input": query_input}
    )
    return response.query_result.fulfillment_text

# -----------------------
# 3. Streamlit UI
# -----------------------
st.title("Customer Support Chatbot")

# Reset chat button
if st.button("Reset Chat"):
    st.session_state.clear()

# Initialize message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input form
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message here...")
    send_button = st.form_submit_button("Send")

# Handle sending
if send_button and user_input:
     # Add user message
    st.session_state.messages.append(("You", user_input))
    # Get bot reply
    bot_reply = detect_intent(user_input)
    st.session_state.messages.append(("Bot", bot_reply))

# Display all messages
for sender, message in st.session_state.messages:
    st.write(f"**{sender}:** {message}")
