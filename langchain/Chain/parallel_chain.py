from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from langchain_core.runnables import RunnableParallel

load_dotenv()

model1 = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
model2 = ChatAnthropic(model_name='claude-3')

prompt1 = PromptTemplate(
    template='Generate short and simple notes from the folllowing text\n{text}',
    input_variables=['text']
)
prompt2 = PromptTemplate(
    template='Generate 5 short questions answer from the following text\n{text}',
    input_variables=['text']
)
prompt3 = PromptTemplate(
    template='merge the provided notes and quiz into a single document\nnotes->{notes} and quiz->{quiz}',
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz': prompt2 | model2 | parser
})

merge_chain = prompt3 | model1 | parser
chain = parallel_chain | merge_chain

result = chain.invoke({'text':''})
print(result)