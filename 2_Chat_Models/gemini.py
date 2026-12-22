import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    # model="gemini-3.8-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    timeout=30,         
    max_retries=1 
)

response = llm.invoke("hello, can you elaborate the gen ai career in short for 2027")
print(response.content)