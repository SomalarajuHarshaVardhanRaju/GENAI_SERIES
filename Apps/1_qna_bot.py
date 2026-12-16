from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


llm = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite")

st.title("🤖 AskBubby - AI QnA Bot")
st.markdown("My QnA Bot With LangChain and Google Gemini !")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)



query = st.chat_input("Ask me anything ?")
if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("User").markdown(query)
    res = llm.invoke(query)
    st.chat_message("Ai").markdown(res.content)
    st.session_state.messages.append({"role":"ai", "content":res.content})


