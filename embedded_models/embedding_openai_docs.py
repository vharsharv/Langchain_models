from langchain_openai import OpenAIEmbeddings 
from dotenv import load_dotenv 
load_dotenv()
embedding=OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)
documents=[
    "delhi is the capital of india",
    "India has most populous youth"
]

result=embedding.embed_documents(documents)
print(str(result))