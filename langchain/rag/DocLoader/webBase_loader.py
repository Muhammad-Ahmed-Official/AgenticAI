# project we can make plugin

from langchain_community.document_loaders import WebBaseLoader

url=''
loader = WebBaseLoader(url)

docs = loader.load()

# chain = prompt | model | parser
# chain.invoke({'question':'', 'text':docs[0].page_content})