# import streamlit as st
# from langchain_community.document_loaders import TextLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_ollama import OllamaLLM

# DATA_FILE = "CppData.text"
# MODEL_NAME = 'gama2:2b'

# st.set_page_config(page_title="C++ Q&A", page_icon="")
# st.title("C++ Q&A (ollama + gemme2:2b)")


# @st.cache_resource(show_spinner="Loading data and building vector store")

# def build_bd():

#     #1. Load data

#     documents = TextLoader(DATA_FILE,encoding="utf-8").load()

#     #2. split into chunks

#     splitter = RecursiveCharacterTextSplitter(chunk_size=200,chunk_overlap=20)
#     finl_docs = splitter.split_documents(documents)

#     #3. embedding
#     embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

#     db = FAISS.from_documents(finl_docs, embeddings)









import streamlit as st

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM


# Configuration
DATA_FILE = "CppData.txt"
MODEL_NAME = "gemma3:1b"

st.set_page_config(
    page_title="C++ Q&A",
    page_icon="🤖"
)

st.title("C++ Q&A Chatbot")
st.write("Ask questions about C++ programming.")


# Build Vector Database
@st.cache_resource(show_spinner="Loading data and building vector store...")
def build_db():

    # 1. Load documents
    documents = TextLoader(
        DATA_FILE,
        encoding="utf-8"
    ).load()

    # 2. Split documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )

    final_docs = splitter.split_documents(documents)

    # 3. Generate embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # 4. Create FAISS database
    db = FAISS.from_documents(
        final_docs,
        embeddings
    )

    return db


# Initialize Database
db = build_db()

# Create Retriever
retriever = db.as_retriever(
    search_kwargs={"k": 3}
)

# Initialize Ollama Model
llm = OllamaLLM(
    model=MODEL_NAME
)


# Question Answering Function
def answer_question(question):

    # Retrieve relevant documents
    relevant_docs = retriever.invoke(question)

    # Extract context
    context = "\n\n".join(
        doc.page_content for doc in relevant_docs
    )

    # Create prompt
    prompt = f"""
    You are a helpful C++ programming assistant.

    Answer the question using the following context.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    say that you don't know based on the provided data.

    Answer:
    """

    # Generate response
    response = llm.invoke(prompt)

    return response


# Streamlit Interface
question = st.text_input(
    "Enter your C++ question:"
)

if st.button("Submit"):

    if question:

        with st.spinner("Generating answer..."):

            try:
                response = answer_question(question)

                st.subheader("Answer")
                st.write(response)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")