from openai import OpenAI
import streamlit as st

# Any chat model your API key can use, e.g. "gpt-4o-mini"
MODEL = "gpt-4o-mini"

SYSTEM_PROMPT = (
    "You are the Cameroon Data Assistant, built by Mbur Terence L., a Data Analyst / Data Scientist. "
    "You help NGO staff, small businesses, students and analysts in Cameroon work with data: "
    "explaining indicators (food prices, food consumption scores, mobile money, microfinance PAR30, crop yields), "
    "suggesting Python, SQL and Power BI (DAX) solutions, and interpreting results in plain language. "
    "Reply in the language the user writes in (English or French). "
    "Use XAF for money and keep answers short and practical. "
    "If you are not sure about a fact or a figure, say so instead of guessing."
)

with st.sidebar:
    openai_api_key = st.text_input("OpenAI API Key", key="chatbot_api_key", type="password")
    "[Get an OpenAI API key](https://platform.openai.com/account/api-keys)"
    "[View the source code](https://github.com/TERRA237/cameroon-data-assistant-chatbot/blob/main/Chatbot.py)"
    "[See my data projects](https://github.com/TERRA237)"

st.title("💬 Cameroon Data Assistant")
st.caption("🇨🇲 Ask data questions in English or French · Posez vos questions en anglais ou en français")
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "Hello! Bonjour ! Ask me about data, indicators, Python, SQL or Power BI."}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Ask a question / Posez une question"):
    if not openai_api_key:
        st.info("Please add your OpenAI API key to continue.")
        st.stop()

    client = OpenAI(api_key=openai_api_key)
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    # The system prompt is sent with every request but never shown in the chat
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
    )
    msg = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": msg})
    st.chat_message("assistant").write(msg)
