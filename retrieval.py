from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch

client = MongoClient("mongodb+srv://priyamgujariya0278_db_user:12102004@cluster0.7cfiurd.mongodb.net/?appName=Cluster0", tlsAllowInvalidCertificates = True)

api_key = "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"

db = client["SMMPRag"]
collection = db["textDoc"]

embedding = OpenAIEmbeddings(api_key=api_key)

vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embedding,
    index_name="SMMP_index"
)

query = "jack is in which jungle?"
query = "jack is in which jungle?"

ans = vector_store.similarity_search(query=query,k=3)

context = " ".join(doc.page_content for doc in ans)

prompt = f"""answer based on following context only.if answer in not found in the comntext say ypu don't know.
context:{context}
Question:{query}
"""

llm = ChatOpenAI(model="gpt-4.1-mini", api_key=api_key)

response = llm.invoke(prompt)

print("Answer:", response.content)