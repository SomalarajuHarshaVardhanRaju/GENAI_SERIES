from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_community.vectorstores import InMemoryVectorStore
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st
from pathlib import Path


### data in st session
if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

if "agent" not in st.session_state:
    st.session_state.agent = None

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


def make_retrieve_tool(vector_store):
    @tool
    def retrieve_context(query: str):
        """Retrieve documents relevant to a query from the knowledge base."""
        docs = vector_store.similarity_search(query=query, k=3)
        return "\n\n".join(doc.page_content for doc in docs)

    return retrieve_context


def process_document(path: Path):

    loader = PyPDFDirectoryLoader(str(path))
    docs = loader.load()


    ## split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
    docs = splitter.split_documents(documents=docs)

    ## embeddings and vector DB
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")
    vector_store = InMemoryVectorStore.from_documents(
        documents=docs,
        embedding=embeddings
    )
    st.session_state.vector_store = vector_store
    st.session_state.agent = create_agent(
        model=llm,
        tools=[make_retrieve_tool(vector_store)],
        system_prompt=system_prompt,
        checkpointer=memory,
    )
    st.session_state.document_uploaded = True

## Create Agent - tool, llm, prompt
llm = ChatGroq(model="openai/gpt-oss-20b")

system_prompt = """You are a helpful assistant that answers questions using the uploaded document.
Always use the retrieve_context tool for questions about the document."""

memory = InMemorySaver()

### Upload Ui
if not st.session_state.document_uploaded:
    uploaded = st.file_uploader(label="Select PDF Files", type=["pdf"], accept_multiple_files=True)
    if uploaded:
        with st.spinner("Processing..."):
            path = Path(__file__).resolve().parent / "doc_files"
            path.mkdir(parents=True, exist_ok=True)
            for file in uploaded:
                with (path / Path(file.name).name).open("wb") as f:
                    f.write(file.getvalue())

            process_document(path)
            st.rerun()

## chat Ui
if st.session_state.document_uploaded and st.session_state.agent:
    for message in st.session_state.messages:
        role = message.get("role")
        content = message.get("content")
        st.chat_message(role).markdown(content)


    query = st.chat_input("Ask anything related to uploaded documents....")
    if query:
        st.session_state.messages.append({"role":"user", "content":query})

        st.chat_message("user").markdown(query)
        response = st.session_state.agent.invoke(
            {"messages":[{"role":"user", "content":query}]},
            {"configurable":{"thread_id":1}}
        )

        answer = response["messages"][-1].content
        st.chat_message("ai").markdown(answer)
        st.session_state.messages.append({"role":"ai", "content":answer})