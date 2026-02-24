🚀 FAQ RAG System using AWS Bedrock

An intelligent Retrieval-Augmented Generation (RAG) system built using AWS Bedrock that answers user queries based on custom FAQ documents.

---

 📌 Project Overview

This project implements a production-style RAG pipeline:

1. Document ingestion
2. Text chunking
3. Embedding generation
4. Vector similarity search
5. Context-aware response generation using AWS Bedrock

It enables accurate and context-driven answers from domain-specific data.

---

 🧠 Architecture

User Query  
↓  
Embedding Generation  
↓  
Vector Search (Top-K Retrieval)  
↓  
Context Injection  
↓  
AWS Bedrock LLM Response  

---

⚙️ Tech Stack

- Python
- AWS Bedrock
- Vector Database
- Embeddings
- Retrieval-Augmented Generation (RAG)

---

## 📂 Project Structure
faq-rag-bedrock/
│
├── app.py # Main application
├── vector_store.py # Embedding + retrieval logic
├── data/ # FAQ documents
├── requirements.txt
└── README.md


---

 🔐 Security

- No AWS credentials stored in repository
- Uses environment variables for authentication

---

 🚀 How to Run

1. Install dependencies:

pip install -r requirements.txt


2. Set AWS credentials:

export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret

3. Run the app:

python app.py


---

 🎯 Key Features

✔ Semantic Search  
✔ Context-Aware Responses  
✔ Scalable Architecture  
✔ Production-Ready Structure  

---

 📌 Future Improvements

- Deploy on AWS EC2
- Add UI using Streamlit
- Add logging & monitoring
- Implement hybrid search

---

👤 Author

Lareb Rehman  
AI & Cloud Enthusiast  
