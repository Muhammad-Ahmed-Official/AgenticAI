from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

# Step 1a - Indexing (Document Ingestion)
video_id = "Vb-48HGNIwg"
transcript = ""
ytt_api = YouTubeTranscriptApi()

try:
    transcript = ytt_api.fetch(video_id)
    text = " ".join(snippet.text for snippet in transcript)
    # print(text)

    # Step 1b - Indexing (Text Splitting)
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100) 
    chunks  = splitter.create_documents([text])
    # print(len(chunks))
    # print(chunks[0].page_content)

except Exception as e:
    print(type(e).__name__)
    print(e)


# Step 1c & 1d - Indexing (Embedding Generation and Storing in Vector Store)
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vector_store = FAISS.from_documents(chunks, embeddings)
# print(vector_store.index_to_docstore_id)

# print(vector_store.get_by_ids(['5ac154b8-014b-4646-9187-d310e9411430']))

# Step 2 - Retrieval
retreiver = vector_store.as_retriever(search_type="similarity", search_kwargs={'k':4})  # 4 similar search output ma dega
# print(retreiver.invoke('What is deepmind'))

# Step 3 - Augmentation
llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=0.2)
prompt = PromptTemplate(
    template="""
        You are a helpful assistant.
        Answer ONLY from the provided transcript context.
        If the context is insufficient, just say you don't know.

        {context}
        Question: {question}
    """,
    input_variables=['context', 'question']
)
question          = "is the topic of football discussed in this video? if yes then what was discussed"
retrieved_docs    = retreiver.invoke(question)
# print(retrieved_docs)

context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
# print(context_text)

final_prompt = prompt.invoke({'context': context_text, 'question': question})
# print(final_prompt)

# Step 4 - Generation
answer = llm.invoke(final_prompt)
print(answer.content)

# runnable pass through use to get same Q as input and output


# METHOD_2
# from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
# from langchain_core.output_parsers import StrOutputParser

# def format_docs(retrieved_docs):
#   context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
#   return context_text

# parallel_chain = RunnableParallel({
#     'context': retreiver | RunnableLambda(format_docs),
#     'question': RunnablePassthrough()
# })
# # the above output the Q and context that we give to LLM

# print(parallel_chain.invoke('who is Demis'))

# parser = StrOutputParser()

# main_chain = parallel_chain | prompt | llm | parser

# print(main_chain.invoke('Can you summarize the video'))