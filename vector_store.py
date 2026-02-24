import faiss
import numpy as np

dimension = 1536
index = faiss.IndexFlatL2(dimension)

def store_embedding(embedding):
    vector = np.array([embedding]).astype("float32")
    index.add(vector)

def search_embedding(query_embedding, k=3):
    query_vector = np.array([query_embedding]).astype("float32")
    D, I = index.search(query_vector, k)
    return D, I
