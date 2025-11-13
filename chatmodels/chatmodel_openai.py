
from langchain_openai import ChatOpenAI 
from dotenv import load_dotenv 
load_dotenv()
model=ChatOpenAI(model='gpt-4')
#result=model.invoke("what is the capital of India?")
result = model.invoke(input("Enter your Q: "))
print(result)