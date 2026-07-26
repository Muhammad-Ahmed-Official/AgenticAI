from dotenv import load_dotenv
load_dotenv()


# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.agents import create_agent
# llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

# def get_weather(city:str) -> str:
#     """Get the weather for a city."""
#     return f"The weather in {city} is sunny."

# agent = create_agent(
#     model=llm,
#     tools=[get_weather],
#     system_prompt="You are a helpful assistant."
# )

# response = agent.invoke({'messages':[{'role':"user", "content":"What is the weather like in New York?"}]})
# print(response['messages'][-1].content)


from langchain.chat_models import init_chat_model
model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")
reponse = model.invoke('Hi, How are you')
print(reponse.content)