# pip install langchain-openai

1
from langchain_ollama import ChatOllama
from langchain_classic.chains import create_sql_query_chain
from langchain_community.utilities import SQLDatabase


from dotenv import load_dotenv
import os


# Load environment variables from .env file
load_dotenv()

# Read the key
api_key = os.getenv('API_KEY')

os.environ["OPENAI_API_KEY"] = api_key



# 1. Initialize Ollama model
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

db = SQLDatabase.from_uri("sqlite:///Chinook.db")

chain = create_sql_query_chain(llm,db)

response = chain.invoke({"question" : "How many employees are there?"})

print(response)
