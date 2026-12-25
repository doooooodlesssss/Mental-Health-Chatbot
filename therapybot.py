# import os
# import streamlit as st
# from langchain.embeddings import HuggingFaceEmbeddings
# from langchain.chains import RetrievalQA
# from langchain_community.vectorstores import FAISS
# from langchain_core.prompts import PromptTemplate
# from langchain_huggingface import HuggingFaceEndpoint

# DB_FAISS_PATH = 'vectorstore/db_faiss'

# # Set page config first
# st.set_page_config(
#     page_title="Therapy Chat",
#     page_icon="🍃",
#     layout="centered"
# )

# @st.cache_resource
# def get_vectorstore():
#     embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
#     db = FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)
#     return db

# def set_custom_prompt(custom_prompt_template):
#     prompt = PromptTemplate(template=custom_prompt_template, input_variables=["context", "question"])
#     return prompt

# def load_llm(huggingface_repo_id, HF_TOKEN):
#     llm = HuggingFaceEndpoint(
#         repo_id=huggingface_repo_id,
#         temperature=0.5,
#         huggingfacehub_api_token=HF_TOKEN,
#         model_kwargs={"max_length": 512}
#     )
#     return llm

# def load_css():
#     css = """
#     <style>
#         /* Main container styling with natural background */
#         .main {
#             background-color: #F0EAD2;
#             font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
#         }
        
#         /* Header styling */
#         .stApp header {
#             background-color: #ADC178;
#             padding: 8px;
#         }
        
#         /* Chat container - minimal and clean */
#         .chat-container {
#             padding: 15px;
#             max-width: 750px;
#             margin: 0 auto;
#             border-radius: 8px;
#             background-color: #F0EAD2;
#         }
        
#         /* User message styling - using dark brown */
#         .user-bubble {
#             display: flex;
#             justify-content: flex-end;
#             margin-bottom: 18px;
#         }
        
#         .user-bubble-content {
#             background-color: #6C584C;
#             color: #F0EAD2;
#             border-radius: 16px 16px 0 16px;
#             padding: 12px 16px;
#             max-width: 70%;
#             box-shadow: 0 1px 1px rgba(0, 0, 0, 0.05);
#             position: relative;
#             font-weight: 400;
#             line-height: 1.5;
#         }
        
#         .user-avatar {
#             margin-left: 8px;
#             width: 34px;
#             height: 34px;
#             border-radius: 50%;
#             background-color: #A98467;
#             display: flex;
#             align-items: center;
#             justify-content: center;
#             font-weight: bold;
#             color: #F0EAD2;
#         }
        
#         /* AI message styling - using mid-tone */
#         .ai-bubble {
#             display: flex;
#             justify-content: flex-start;
#             margin-bottom: 18px;
#         }
        
#         .ai-bubble-content {
#             background-color: #A98467;
#             color: #F0EAD2;
#             border-radius: 16px 16px 16px 0;
#             padding: 12px 16px;
#             max-width: 70%;
#             box-shadow: 0 1px 1px rgba(0, 0, 0, 0.05);
#             line-height: 1.5;
#         }
        
#         .ai-avatar {
#             margin-right: 8px;
#             width: 34px;
#             height: 34px;
#             border-radius: 50%;
#             background-color: #ADC178;
#             display: flex;
#             align-items: center;
#             justify-content: center;
#             color: #F0EAD2;
#         }
        
#         /* Hide default Streamlit elements for cleaner UI */
#         #MainMenu, footer, header {
#             visibility: hidden;
#         }
        
#         /* Custom input box - subtle and minimal */
#         .input-container {
#             display: flex;
#             margin-top: 15px;
#             padding: 8px;
#             background-color: #F0EAD2;
#             border: 1px solid #A98467;
#             border-radius: 20px;
#         }
        
#         .stTextInput > div > div > input {
#             background-color: #F0EAD2;
#             color: #6C584C;
#             border-color: #A98467;
#         }
        
#         /* Title styling - calm and minimal */
#         .title-container {
#             text-align: center;
#             margin-bottom: 25px;
#             margin-top: 10px;
#         }
        
#         .title-container h1 {
#             color: #6C584C;
#             font-size: 24px;
#             font-weight: 500;
#             letter-spacing: 0.5px;
#         }
        
#         /* Override Streamlit's default chat message containers */
#         .stChatMessage {
#             background-color: transparent !important;
#             border: none !important;
#             padding: 0 !important;
#         }
        
#         .stChatMessage [data-testid="StChatMessageContent"] {
#             background-color: transparent !important;
#             border: none !important;
#             padding: 0 !important;
#             overflow-wrap: break-word;
#         }
        
#         /* Avatar styling for chat message avatars */
#         [data-testid="chat-message-avatar"] {
#             background-color: transparent !important;
#         }
        
#         /* Loading animation */
#         .stSpinner {
#             border-top-color: #ADC178 !important;
#         }
        
#         /* Chat input styling */
#         .stChatInputContainer {
#             background-color: #F0EAD2 !important;
#             border: 1px solid #A98467 !important;
#             border-radius: 20px !important;
#         }
        
#         .stChatInputContainer:focus-within {
#             box-shadow: 0 0 0 1px #ADC178 !important;
#             border-color: #ADC178 !important;
#         }
        
#         [data-testid="stChatInput"] {
#             background-color: #F0EAD2 !important;
#             color: #6C584C !important;
#         }
        
#         /* Button styling */
#         .stButton button {
#             background-color: #ADC178 !important;
#             color: #F0EAD2 !important;
#             border: none !important;
#         }
        
#         .stButton button:hover {
#             background-color: #8fa563 !important;
#         }
        
#         /* App background - full height with natural tone */
#         .appview-container {
#             background-color: #F0EAD2;
#         }
        
#         .css-1544g2n {
#             padding: 3rem 1rem !important;
#         }
#     </style>
#     """
#     st.markdown(css, unsafe_allow_html=True)

# def main():
#     # Load custom CSS
#     load_css()
    
#     # Custom title with icon
#     st.markdown('<div class="title-container"><h1>How have you been feeling lately? 🍃</h1></div>', unsafe_allow_html=True)
    
#     if 'messages' not in st.session_state:
#         st.session_state.messages = []
    
#     # Messages container
#     chat_container = st.container()
    
#     with chat_container:
#         # Display chat messages
#         for message in st.session_state.messages:
#             if message['role'] == 'user':
#                 st.markdown(f"""
#                 <div class="user-bubble">
#                     <div class="user-bubble-content">{message['content']}</div>
#                     <div class="user-avatar">👤</div>
#                 </div>
#                 """, unsafe_allow_html=True)
#             else:
#                 st.markdown(f"""
#                 <div class="ai-bubble">
#                     <div class="ai-avatar">🌿</div>
#                     <div class="ai-bubble-content">{message['content']}</div>
#                 </div>
#                 """, unsafe_allow_html=True)
    
#     # Add some space
#     st.markdown("<br>" * 2, unsafe_allow_html=True)
    
#     # Input area at the bottom
#     prompt = st.chat_input("Tell me how you're feeling today...")
    
#     if prompt:
#         # Add user message to session state
#         st.session_state.messages.append({'role': 'user', 'content': prompt})
        
#         # Add user message to UI
#         st.markdown(f"""
#         <div class="user-bubble">
#             <div class="user-bubble-content">{prompt}</div>
#             <div class="user-avatar">👤</div>
#         </div>
#         """, unsafe_allow_html=True)
        
#         # Process the response
#         custom_prompt_template = """
#             Use the pieces of information provided in the context to answer the user's question.
#             If you don't know the answer, just say that you don't know how to help them right now, don't try to make up an answer.
#             Don't provide anything out of the given context.
#             Act like a therapist and respond in calm ways making sure it feels like an actual conversation with a human.
#             Encourage them to talk to you and open up about the problems.
#             Generate responses with empathy and ask them questions.
#             Finish the answer in around 500 words or less as per request.

#             Context: {context}
#             Question: {question}

#             Start the answer directly. No small talk. Make it about the user more. Finish the answer in around 500 words or less as per request.
#             """

#         huggingface_repo_id = "mistralai/Mistral-7B-Instruct-v0.3"
#         HF_TOKEN = os.getenv("HF_TOKEN")

#         try:
#             with st.spinner("Thinking..."):
#                 vectorstore = get_vectorstore()
#                 if vectorstore is None:
#                     st.error("Failed to load the vector store")

#                 qa_chain = RetrievalQA.from_chain_type(
#                     llm=load_llm(huggingface_repo_id=huggingface_repo_id, HF_TOKEN=HF_TOKEN),
#                     chain_type="stuff",
#                     retriever=vectorstore.as_retriever(search_kwargs={'k': 3}),
#                     return_source_documents=True,
#                     chain_type_kwargs={'prompt': set_custom_prompt(custom_prompt_template)}
#                 )

#                 response = qa_chain.invoke({'query': prompt})
#                 result = response["result"]
                
#                 # Clean result and add to state
#                 clean_result = result.replace("```", "")
#                 st.session_state.messages.append({'role': 'assistant', 'content': clean_result})
                
#                 # Display AI response
#                 st.markdown(f"""
#                 <div class="ai-bubble">
#                     <div class="ai-avatar">🌿</div>
#                     <div class="ai-bubble-content">{clean_result}</div>
#                 </div>
#                 """, unsafe_allow_html=True)
                
#                 # Force a rerun to update the UI
#                 # st.experimental_rerun()

#         except Exception as e:
#             error_msg = f"Sorry, I encountered an error: {str(e)}"
#             st.markdown(f"""
#             <div class="ai-bubble">
#                 <div class="ai-avatar">🌿</div>
#                 <div class="ai-bubble-content">{error_msg}</div>
#             </div>
#             """, unsafe_allow_html=True)
#             st.session_state.messages.append({'role': 'assistant', 'content': error_msg})

# if __name__ == "__main__":
#     main()


import os
import streamlit as st

from langchain.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEndpoint

DB_FAISS_PATH = 'vectorstore/db_faiss'

@st.cache_resource
def get_vectorstore():
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    db = FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)
    return db

def set_custom_prompt(custom_prompt_template):
    prompt = PromptTemplate(template=custom_prompt_template, input_variables=["context", "question"])
    return prompt

def load_llm(huggingface_repo_id, HF_TOKEN):
    llm = HuggingFaceEndpoint(
        repo_id=huggingface_repo_id,
        temperature=0.5,
        huggingfacehub_api_token=HF_TOKEN,
        model_kwargs={"max_length": 512}
    )
    return llm

def load_css():
    with open("static/style.css", "r") as f:
        css=f"<style>{f.read()}</style"
        st.markdown(css, unsafe_allow_html=True)

# conversation=ConversationChain(
#     llm=llm
#     memory=ConversationSummaryMemory(llm=load_llm)
# )

def main():
    st.title("How have you been feeling lately? ")

    if 'messages' not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        st.chat_message(message['role']).markdown(message['content'])

    prompt = st.chat_input("Ask anything")

    if prompt:
        st.chat_message('user').markdown(prompt)
        st.session_state.messages.append({'role': 'user', 'content': prompt})

        custom_prompt_template = """
            Use the pieces of information provided in the context to answer the user's question.
            If you don't know the answer, just say that you don't know how to help them right now, don't try to make up an answer.
            Don't provide anything out of the given context.
            Act like a therapist and respond in calm ways making sure it feels like an actual conversation with a human.
            Encourage them to talk to you and open up about the problems.
            Generate responses with empathy and ask them questions.

            Context: {context}
            Question: {question}

            Start the answer directly. No small talk. Make it about the user more.
            """

        huggingface_repo_id = "mistralai/Mistral-7B-Instruct-v0.3"
        HF_TOKEN = os.getenv("HF_TOKEN")

        try:
            vectorstore = get_vectorstore()
            if vectorstore is None:
                st.error("Failed to load the vector store")

            qa_chain = RetrievalQA.from_chain_type(
                llm=load_llm(huggingface_repo_id=huggingface_repo_id, HF_TOKEN=HF_TOKEN),
                chain_type="stuff",
                retriever=vectorstore.as_retriever(search_kwargs={'k': 3}),
                return_source_documents=True,
                chain_type_kwargs={'prompt': set_custom_prompt(custom_prompt_template)}
            )

            response = qa_chain.invoke({'query': prompt})

            result = response["result"]
            source_documents = response["source_documents"]

            # Remove any Markdown syntax that might trigger code blocks
            clean_result = result.replace("```", "")

            # Use st.write() instead of markdown to avoid code blocks
            st.chat_message('assistant').write(clean_result)

            st.session_state.messages.append({'role': 'assistant', 'content': clean_result})

        except Exception as e:
            st.error(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
