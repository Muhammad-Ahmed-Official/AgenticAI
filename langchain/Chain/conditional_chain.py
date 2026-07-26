from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from operator import itemgetter

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

parser = StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(description='Give sentiment of the feedback')

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template='Classify the sentiment of the following feedback text in to positive or negative\n{feedback}\n{format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction':parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser2
# result = classifier_chain.invoke({"feedback":"This is terrible smartphone"}).sentiment
# print(result)

prompt2 = PromptTemplate(
    template='Write an appropriate response to this positive feedback\n{feedback}',
    input_variables=['feedback'],
    # partial_variables={'format_instruction':parser2.get_format_instructions()}
)

prompt3 = PromptTemplate(
    template='Write an appropriate response to this negative feedback\n{feedback}',
    input_variables=['feedback'],
    # partial_variables={'format_instruction':parser2.get_format_instructions()}
)

# this is x (sentiment='negative')
# the below is if else of langchain 
branch_chain = RunnableBranch(
    (lambda x:x["sentiment"] == 'positive', prompt2 | model | parser),
    (lambda x:x["sentiment"] == 'negative', prompt3 | model | parser),
    RunnableLambda (lambda x:"could not find sentiment")
)
chain = classifier_chain | branch_chain

result =  chain.invoke({'feedback':"This is terrible phone"})
print(result)