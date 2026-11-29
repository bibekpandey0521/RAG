# pip install langchain-openai

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM,ChatOllama
from langchain_classic.chains.router import MultiPromptChain
from dotenv import load_dotenv
import os

# load environment variables from .env file

load_dotenv()

# Read the key
api_key = os.getenv('API_KEY')

os.environ["OPENAI_API_KEY"] = api_key

# Intialize LLM
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

# Route templates
begineer_template = '''You are a physics teacher who is really
focused on beginners and explaining complex topics in simple to understand terms.
You assume no prior  knowledge.Here is the question\n{input}
'''

expert_template = '''You are a world expert physics professor who explains physics topics
to advanceed members.You can assume anyone you answer has a 
PhD level understanding of Physics.Here is the question\n{input}'''

empty_template = 'empty'


# Route prompts 
prompt_infos = [
    {'name' : 'empty','description' : 'Replies to empty questions','prompt_template' : empty_template},
    {'name' : 'advanced physics','description' : 'Answer advanced phyiscs questions',
     'prompt_template' : expert_template},
    {'name' : 'begineer physics','description' : 'Answers basic beginner physics questions',
       'prompt_template' :begineer_template},


]

# Routing Chain Call
chain = MultiPromptChain.from_prompts(llm,prompt_infos,verbose=True)

print(chain.invoke("How do magnets work explain?"))
print(chain.invoke("How do Feynman Diagrams work?"))