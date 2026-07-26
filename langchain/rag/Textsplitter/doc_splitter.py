from langchain_text_splitters import RecursiveJsonSplitter, Language
text = """

"""

splitter = RecursiveJsonSplitter.from_language(
    language = Language.PYTHON, # use for mulyiple lang  and mark down file
    chunk_size = 100,
    chunk_overlap = 0
)

chunk = splitter.split_text(text)
print(chunk)