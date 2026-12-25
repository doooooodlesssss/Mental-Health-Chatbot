import os

from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Check if the token is loaded correctly
HF_TOKEN = os.getenv("HF_TOKEN")


# setup llm
# HF_TOKEN=os.environ.get("HF_TOKEN")
huggingface_repo_id="mistralai/Mistral-7B-Instruct-v0.3"

def load_llm(huggingface_repo_id):
    llm=HuggingFaceEndpoint(
        repo_id=huggingface_repo_id,
        temperature=0.5,
        huggingfacehub_api_token=HF_TOKEN,  
        model_kwargs={"max_length": 512}
    )
    return llm

#connect llm w faiss
DB_FAISS_PATH="vectorstore/db_faiss"
custom_prompt_template="""
Use the peices of information provided in the context to answer user's question.
If you dont know the answer, just say that you dont know how to help them right now, dont try to make up an answer.
Dont provide anything out of the given context.
Act like a therapist and respond in calm ways making sure it feels like an actual conversation with a human. 
Encourage them to talk to you and open up about the problems.
Generate responses with empathy and ask them questions.

Context: {context}
Question: {question}

Start the answer directly. No small talk. Make it about the user more.
"""
def set_custom_prompt(custom_prompt_template):
    prompt=PromptTemplate(template=custom_prompt_template, input_variables=["context", "question"])
    return prompt


embedding_model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db=FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)

#create QA cgain
qa_chain=RetrievalQA.from_chain_type(
    llm=load_llm(huggingface_repo_id) ,
    chain_type="stuff" ,
    retriever=db.as_retriever(search_kwargs={'k':3}) ,
    return_source_documents=True ,
    chain_type_kwargs={'prompt': set_custom_prompt(custom_prompt_template)}
)


#invoke chain w query
user_query=input("Write query here: ")
response = qa_chain.invoke({'query': user_query})  # Ensure key is 'query'

# response = qa_chain.invoke({'context': '', 'question': user_query})  

print("RESULT: ", response.get("result", "No response generated."))
print("SOURCE DOC: ", response.get("source_documents", "No source documents found."))

# print("RESULT: ", response["result"])
# print("SOURCE DOC: ", response["source_documents"])
