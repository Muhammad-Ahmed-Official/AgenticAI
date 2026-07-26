#  Structured output parser is depricated in updated version
# langchain core has mostly resuable library things but in langchain less reusable things it has ,



# Pydantic output parser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
class Person(BaseModel):
    name: str = Field(description="Name od person")
    age: int = Field(gt=10, description="Age of person")
    city: str = Field(description="Name of city person belong to")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template='Generate the name, age, and city of a fictional {place} person\n{format_instructions}',
    input_variables=['place'],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)

# prompt = template.invoke({"place":"Pakistani"})
# print(prompt)
# result = model.invoke(prompt)
# output = parser.parse(result.content)
chain = template | model | parser
output = chain.invoke({"place":"German"})
print(output)

# from langchain_core.output_parsers import JsonOutputParser
# from langchain.output_parsers import StructuredOutputParser, ResponseSchema

# schema = [
#     ResponseSchema(name='fact_1', description='Fact 1 about the topic'),
#     ResponseSchema(name='fact_2', description='Fact 2 about the topic'),
#     ResponseSchema(name='fact_3', description='Fact 3 about the topic')
# ]
# parser = StructuredOutputParser.from_response_schemas(schema)

# template = PromptTemplate(
#     template="Give 3 facts about {topic}\n{format_instructions}",
#     input_variables=["topic"],
#     partial_variables={
#         "format_instructions": parser.get_format_instructions()
#     }
# )

# prompt = template.invoke({"topic": "black hole"})
# result = model.invoke(prompt)
# output = parser.parse(result.content)
# print(output)