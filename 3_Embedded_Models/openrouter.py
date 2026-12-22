import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

embedding = OpenAIEmbeddings(
    model="nvidia/nemotron-3.5-embed-1b:free",
    dimensions=320,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    check_embedding_ctx_length=False
)

result = embedding.embed_query("Delhi is the capital of India")
print(str(result))