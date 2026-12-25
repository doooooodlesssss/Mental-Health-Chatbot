# Mental Health Chatbot

A chatbot that answers in a calm, supportive tone and bases its replies on psychology books. It uses retrieval-augmented generation (RAG): it finds the most relevant passages first, then asks a language model to reply using them.

> **This is a student project, not medical care.** It can be wrong and it can't handle emergencies. If you're in crisis, contact your local emergency number or find a helpline at [findahelpline.com](https://findahelpline.com/).

## How it works

1. `mem_for_llm.py` reads PDFs from `data/`, splits them into 500-character chunks and stores their embeddings (`all-MiniLM-L6-v2`) in a FAISS index.
2. When you send a message, the app finds the three closest chunks.
3. Mistral-7B-Instruct, called through Hugging Face, writes a reply from those chunks.

Each message is answered on its own. The chat history stays on screen but isn't sent to the model.

## Setup

You need Python 3 and a [Hugging Face access token](https://huggingface.co/settings/tokens).

```bash
git clone https://github.com/doooooodlesssss/Mental-Health-Chatbot.git
cd Mental-Health-Chatbot
pip install -r requirements.txt
```

The source books aren't included because of copyright. Put your own PDFs in a `data/` folder, then build the index:

```bash
python mem_for_llm.py
```

## Run

Set your token, then start the web app:

```bash
export HF_TOKEN=your-token
streamlit run therapybot.py
```

To ask one question in the terminal instead:

```bash
python connect_to_llm.py
```

## Files

| File | What it does |
|---|---|
| `therapybot.py` | Streamlit chat app |
| `mem_for_llm.py` | Builds the search index from your PDFs |
| `connect_to_llm.py` | Command-line version, for testing |
