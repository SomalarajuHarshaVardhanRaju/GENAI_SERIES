
from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver


# Page configuration
st.set_page_config(
    page_title="Groq Q&A Bot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Groq Q&A Bot")
st.caption("Ask questions using Groq and Google Search")


# Initialize LLM and tools
@st.cache_resource
def initialize_agent():

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    search_wrapper = GoogleSerperAPIWrapper()

    @tool
    def google_search(query: str) -> str:
        """Search Google for current information about a topic."""
        return search_wrapper.run(query)

    tools = [google_search]

    memory = MemorySaver()

    agent = create_agent(
        model=llm,
        tools=tools,
        checkpointer=memory,
        system_prompt=(
            "You are a helpful AI assistant. "
            "Use Google Search when current information is required. "
            "Provide clear and accurate answers."
        )
    )

    return agent


agent = initialize_agent()


# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
question = st.chat_input("Ask your question...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = agent.invoke(
                    {
                        "messages": [
                            {"role": "user", "content": question}
                        ]
                    },
                    {
                        "configurable": {
                            "thread_id": "groq-qna-session"
                        }
                    }
                )

                answer = response["messages"][-1].content

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {str(e)}")
