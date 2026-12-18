from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient
from langgraph.graph import StateGraph, START, END
from openai import OpenAI

api_key = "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"


looader = TextLoader("example.txt")
documents = looader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 100
)

docs = text_splitter.split_documents(documents)
embeding = OpenAIEmbeddings(api_key = api_key)
client = MongoClient("mongodb+srv://priyamgujariya0278_db_user:12102004@cluster0.7cfiurd.mongodb.net/?appName=Cluster0", tlsAllowInvalidCertificates = True)

db = client["Expreg"]
collection = db["expDoc"]

for doc in docs:
    embeding = embeding.embed_query(doc.page_content)
    document_data = {
        "text" : doc.page_content,
        "embeding" : embeding
    } 

collection.insert_one(document_data)

print("Document inserted and stored in MngoDB!")