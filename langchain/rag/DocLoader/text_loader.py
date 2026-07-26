from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
prompt = PromptTemplate(
    template='write a summary for the following\n{poem}'
)
parser = StrOutputParser()


loader = TextLoader('rag/cricket.txt', encoding='utf-8')
docs = loader.load()
# print(docs)  it store as a list of doc
# print(type(docs))
# print(len(docs))
# print(type(docs[0]))
# print(docs[0].metadata) # page content

chain = prompt | model | parser
result = chain.invoke({'poem':docs[0].page_content})
print(result)