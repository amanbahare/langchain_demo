from langchain_core.messages import HumanMessage, SystemMessage, AIMessage 
from langchain_openai import ChatOpenAI 
import os
from dotenv import load_dotenv 
load_dotenv() 

model = ChatOpenAI(
    model="nvidia/nemotron-3.5-super-vl:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

messages = [
    SystemMessage(content='You are a helpful assistant'), 
    HumanMessage(content='Tell me about Langchain')
]

result = model.invoke(messages) 

messages.append(AIMessage(content=result.content)) 
print(messages) 
                