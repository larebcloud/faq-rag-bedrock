import boto3
import json
from vector_store import store_embedding, search_embedding

# Create Bedrock client
bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)


def get_embedding(text):
    response = bedrock.invoke_model(
        modelId="amazon.titan-embed-text-v1",
        body=json.dumps({
            "inputText": text
        }),
        contentType="application/json",
        accept="application/json"
    )



    response_body = json.loads(response["body"].read())
    return response_body["embedding"]



def generate_answer(context, question):

    prompt = f"""
You are a helpful assistant.
Answer the question using ONLY the context below.

Context:
{context}

Question:
{question}
"""

    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-sonnet-20240229-v1:0",
        body=json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 500,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }),
        contentType="application/json",
        accept="application/json"
    )

    response_body = json.loads(response["body"].read())
    return response_body["content"][0]["text"]

if __name__ == "__main__":

   with open("india.txt", "r") as f:
    documents = [line.strip() for line in f if line.strip()]


    documents = [
        
    ]


    for doc in documents:
        emb = get_embedding(doc)
        store_embedding(emb)

    print("Stored documents in FAISS")

   
    while True:
        query = input("\nAsk your question (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        query_embedding = get_embedding(query)
        distances, indices = search_embedding(query_embedding, k=3)

        retrieved_docs = [documents[i] for i in indices[0]]
        context = "\n".join(retrieved_docs)

        print("\nRetrieved Context:")
        print(context)

        answer = generate_answer(context, query)

        print("\nFinal Answer:")
        print(answer)
