import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

embedding = OpenAIEmbeddings(
    model="nvidia/nemotron-3.5-embed-1b:free",
    dimensions=200,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    check_embedding_ctx_length=False
)

documents = [
    "Delhi is the capital of india",
    "Paris is the capital of France",
    "kolkata is the capital of west bengal"
]

result = embedding.embed_documents(documents)
print(str(result))