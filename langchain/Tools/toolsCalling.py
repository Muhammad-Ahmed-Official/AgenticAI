from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import requests
from langchain_core.tools import InjectedToolArg
from typing import Annotated
from langchain_core.messages import ToolMessage

load_dotenv()
# tool create
# @tool
# def mutiply(a: int, b:int) -> int:
#     """ Give 2 numbers a and b this tools returns their product"""
#     return a * b
# result = mutiply.invoke({"a": 3, "b": 4})
# print(result)
# print(mutiply.name, mutiply.description, mutiply.args)

# tool binding
# llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash')
# llm_bind = llm.bind_tools([mutiply])
# print(llm_bind.invoke("hi"))
# query = HumanMessage('can you multiply 3 with 1000')
# messages = [query]
# print(messages)
# result = llm_bind.invoke(messages)
# print(result)
# messages.append(result)  # append user query ask by user
# # print(messages)
# [HumanMessage(content='can you multiply 3 with 1000', additional_kwargs={}, response_metadata={}), AIMessage(content='', additional_kwargs={'function_call': {'name': 'mutiply', 'arguments': '{"a": 3, "b": 1000}'}, '__gemini_function_call_thought_signatures__': {'d0a9a8c3-36db-4b5a-bdaa-e82b279d7146': 'CrECARFNMg99X9QGLQxH0ZnSD599KnR00WFS7Hg7oh0Go9txkV6H1qkL1dtL+3I+8WDotX2UvUpMv38C0YdOz5uwhoqYsvQQR8YVtj103quzrfIq3hMHHuihQcjP7duSEJMoS8i1PORbzONFQjlPnuH1xDKYFG9iTmZW4MDzFV4aEav0Rv40nuudgsM5A1Wno7PKfA/juEmL0NNwJRfi/c9ViTT/AqklDi/01IOmNo8cogmgaFNp8nZO4b+7OhWxUpdCJVdLZPUx845CV8DnUNCVBMgkhs3WDATAaaD0BrIhz2+IfON9LwfpZ3pUm9yiAnALF7KVEJUpZh6HIn3S2sTdBTqbUrm97REbsTHDaa1YftIBTU0bW4XLrpr5GT5pv1PJASgoDdHUcoxCkgiAIm2pUY8='}}, response_metadata={'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'model_provider': 'google_genai'}, id='lc_run--019f999b-416e-7b72-b5b3-c4a9af2a3fb4-0', tool_calls=[{'name': 'mutiply', 'args': {'a': 3, 'b': 1000}, 'id': 'd0a9a8c3-36db-4b5a-bdaa-e82b279d7146', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 66, 'output_tokens': 100, 'total_tokens': 166, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 78}})]

# tool_result = mutiply.invoke(result.tool_calls[0])
# print(tool_result) # return ToolMessage  content='3000' name='mutiply' tool_call_id='b3fadaab-b7cd-42b8-821f-9d698304e561'
# result2 = messages.append(tool_result)
# out = llm_bind.invoke(messages).content
# print(out) #The product of 3 and 1000 is 3000.


# tool create
@tool
def get_conversationfactor(base_currency:str, target_currency: str) -> float:
    """
    This function fetches the currency conversion factor between a given base currency and a target currency
    """
    url = f'https://v6.exchangerate-api.com/v6/c754eab14ffab33112e380ca/pair/{base_currency}/{target_currency}'
    response = requests.get(url)
    return response.json()
# print(get_conversationfactor.invoke({'base_currency':'USD', 'target_currency':'PKR'}))

@tool
def convert(base_currency_value:int, conversation_rate: float) -> float:  
    #Ijnectedtool Arg means llm do not try to fill this argument. I developer will inject this value after running earlier tool 
    """ given a currency conversion rate this function calculates the target currency value from a given base currency value """
    return base_currency_value * conversation_rate
# print(convert.invoke({'base_currency_value': 10, 'conversation_rate': 277.6945}))


# tool binding
llm = ChatGoogleGenerativeAI(model='gemini-3.6-flash')
llm_with_tools = llm.bind_tools([get_conversationfactor, convert])
messages = [HumanMessage('What is the conversion factor between PKR and USD, and based on that can you convert 10 pkr to usd')]
# print(messages)

ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)
for tool_call in ai_message.tool_calls:
    if tool_call["name"] == "get_conversationfactor":
        result = get_conversationfactor.invoke(tool_call["args"])
        tool_message = ToolMessage(
            content=str(result),
            tool_call_id=tool_call["id"]
        )
        messages.append(tool_message)

# print(messages)

final_response = llm_with_tools.invoke(messages)
print(final_response.tool_calls)

for tool_call in final_response.tool_calls:
    if tool_call["name"] == "convert":
        result = convert.invoke(tool_call["args"])
        tool_message = ToolMessage(
            content=str(result),
            tool_call_id=tool_call["id"]
        )
        messages.append(final_response)
        messages.append(tool_message)

answer = llm_with_tools.invoke(messages)
print(answer.content)