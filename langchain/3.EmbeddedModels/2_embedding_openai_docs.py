from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
embedding = OpenAIEmbeddings(model="", dimensions=32)
documents = [
    "Islamabad is capital of Pakistan",
    "Paris is the capital of France",
    "Kolkata is the capital of West Bengal"
]
result = embedding.embed_documents(documents)
print(str(result))