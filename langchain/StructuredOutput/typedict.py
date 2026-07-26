# from typing import TypedDict, Annotated, Optional, Literal
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# # class Person(TypedDict):
# #     name: str
# #     age: int
# # new_Person = Person = {'name': 'hamza', 'age': 123}
# # print(new_Person)

# load_dotenv()

# model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

# class Review(TypedDict):
#     summary: Annotated[str, "A brief summary of the review"]
#     sentiment: Annotated[Literal["pos", 'neg'], "Return sentiment of the review either negative, positive or neutral"]
#     Pros: Annotated[Optional[list[str]], "Write down all purpose inside a list"]

# structured_model = model.with_structured_output(Review)

# result = structured_model.invoke("""The hardware is great, but sokftware feels bloated, Hoping for software update to fix this""")
# print(result)
# print(result['summary'])


# With Pydentic

from typing import TypedDict, Annotated, Optional, Literal
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydentic import BaseModel, Field, Optional

# class Person(TypedDict):
#     name: str
#     age: int
# new_Person = Person = {'name': 'hamza', 'age': 123}
# print(new_Person)

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

class Review(BaseModel):
    summary: str = Field(description="A brief summary of the review") 
    sentiment: Literal['pos', 'neg'] = Field(description="Return sentiment of the review either negative, positive")
    pros: Optional[list[str]] = Field(default=None, description="Write down all purpose inside a list")

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""The hardware is great, but sokftware feels bloated, Hoping for software update to fix this""")
print(result)
# print(result['summary'])