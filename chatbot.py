from langchain_openai import ChatOpenAI 
from dotenv import load_dotenv 
import os
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

load_dotenv() 

model = ChatOpenAI(
    model="nvidia/nemotron-3.5-super-vl:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

chat_history = [
    SystemMessage(content= 'You are a helpful AI assistant')
]
while True:
    user_input = input('You: ') 
    if user_input == 'exit' :
        break 
    chat_history.append(HumanMessage(content=user_input))
    result = model.invoke(chat_history)    
    chat_history.append(AIMessage(content=result.content))
    print("AI: ", result.content)
    