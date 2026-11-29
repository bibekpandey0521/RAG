
from operator import itemgetter

from langchain_ollama import ChatOllama
from langchain_classic.chains import create_sql_query_chain
from langchain_community.utilities import SQLDatabase
from langchain_community.tools.sql_database.tool import QuerySQLDatabaseTool

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

"""
 1. Initialize Ollama
"""
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

""" 
2. Connect to database
"""

db = SQLDatabase.from_uri("sqlite:///Chinook.db")

"""
    3. SQL generation chain
"""
sql_query_chain = create_sql_query_chain(llm,db)

"""
   4. SQL execution tool
"""

execute_query = QuerySQLDatabaseTool(db=db)
"""
5. Answer generation chain
"""


answer_prompt = ChatPromptTemplate.from_template(
    """
    You are a database assistant.
    Answer the user's question using the SQL query
    and database result provided below.
    Do not invent information.
    Question: {question}
    SQL Query: {query}
    SQL Result: {result}
    Provide a clear and concise answer.
    """
)

answer_chain = (answer_prompt| llm | StrOutputParser())


"""
6. Combine all chains
"""


chain = (RunnablePassthrough.assign(query=sql_query_chain)
    .assign(result=itemgetter("query") | execute_query)
    .assign(answer=answer_chain)
)


"""
 7. Execute complete chain
"""
question = "How many employees are there?"

response = chain.invoke({"question": question})

"""
8. Display results
"""

print("\nUser Question:")
print(response["question"])

print("\nGenerated SQL:")
print(response["query"])

print("\nDatabase Result:")
print(response["result"])

print("\nFinal Answer:")
print(response["answer"])
