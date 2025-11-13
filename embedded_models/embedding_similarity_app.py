from langchain_openai import OpenAIEmbeddings 
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity 
load_dotenv() 

embedding=OpenAIEmbeddings(model='text-embedding-3-large', dimensions=300)

documents=[
    "Virat kohli is one of the most aggressive palyer",
    "Dhoni is one of the fastest runners",
    "Sachin is known as god of cricket"

]
query="tell me about sachin?"

doc_embedding=embedding.embed_documents(documents)

query_embedding=embedding.embed_query(query)

scores=cosine_similarity([query_embedding],doc_embedding)[0]

index, score = sorted(list(enumerate(scores)), key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("similarity score is:", score)