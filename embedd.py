import ollama
import chromadb

documents = [
  "Llamas are members of the camelid family meaning they're closely related to vicuñas and camels",
  "Llamas were first domesticated and used as pack animals 4,000 to 5,000 years ago in the Peruvian highlands",
  "Llamas can grow as much as 6 feet tall though the average llama is between 5'6 and 5'9 tall",
  "Llamas weigh between 280 and 450 pounds and can carry 25-30% of their body weight",
  "Llamas are vegetarians and have very efficient digestive systems",
  "Llamas live to be about 20 years old, though some live 15 years and others 30",
]

client = chromadb.Client()
collection = client.create_collection(name="docs")

# Store embeddings (Batch processing)
response = ollama.embed(
    model="nomic-embed-text:latest",
    input=documents
)
vectors = response["embeddings"]

collection.add(
    ids=[str(i) for i in range(len(documents))],
    embeddings=vectors,
    documents=documents
)

query = "What animals are llama related to? How much do they weight?"

response = ollama.embed(
    model="nomic-embed-text:latest",
    input=[query]
)
print(response)
query_vector = response["embeddings"][0]

result = collection.query(
    query_embeddings=[query_vector],
    n_results=3
)
print(result)
data = "\n".join(result["documents"][0])

output = ollama.generate(
    model="gemma3:1b",
    prompt=f"Using this data: {data}. Respond to this prompt: {query}. Do not use emojis."
)

print(output["response"])
