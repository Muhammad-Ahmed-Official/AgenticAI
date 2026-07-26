from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Define the model
# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-2-2b-it",
#     task="text-generation"
# )
# model = ChatHuggingFace(llm=llm)

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

template1 = PromptTemplate(
    template = "Write a detail report on {topic}",
    input_variables = ['topic']
)

template2 = PromptTemplate(
    template = "Write a 5 lines summary on folloeing text. /n {text}",
    input_variables = ['text']
)

# prompt1 = template1.invoke({'topic':'black hole'})
# result = model.invoke(prompt1)
# prompt2 = template2.invoke({'text':result.content})
# result1 = model.invoke(prompt2)
# print(result1.content)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser
result = chain.invoke({"topic":"black hole"})
print(result)