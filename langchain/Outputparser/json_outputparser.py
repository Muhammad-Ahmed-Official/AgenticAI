from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me 5 facts about {topic} /n {format_instruction}",
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

# prompt = template.format()
# result =  model.invoke(prompt)
# output = parser.parse(result.content)
chain = template | model | parser
output = chain.invoke({'topic':'black hole'}) # for invoke calling must pass input 
print(output)
# print(output['name'])