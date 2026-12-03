# pip install crewai
# pip install crewai-tools



from crewai import Agent, Task, Crew, LLM
from crewai_tools import DirectoryReadTool, FileReadTool
from crewai.tools import BaseTool
from ddgs import DDGS
from pydantic import BaseModel, Field

# from dotenv import load_dotenv
# import os

llm = LLM(
    model="ollama/llama3.2:1b",
    base_url="http://localhost:11434",
    context_window_size=8192
)

MODEL_NAME = "ollama/llama3.2:1b"
OLLAMA_URL = "http://localhost:11434"
WEBSITE_URL = "https://en.wikipedia.org/wiki/Artificial_intelligence"


# Define Sales Representative Agent
sales_rep_agent = Agent(
    role="Sales Representative",

    goal=(
        "Identify high-value leads that match our ideal customer profile "
        "and find potential customers who are most likely to convert."
    ),

    backstory=(
        "You are an experienced Sales Representative working at ABC Company. "
        "You specialize in identifying potential customers, researching "
        "companies, understanding customer needs, and discovering business "
        "opportunities. You carefully analyze customer profiles, company "
        "information, industry trends, and business requirements to identify "
        "high-quality leads. Your mission is to find prospects that align "
        "with the company's ideal customer profile, prioritize promising "
        "leads, and provide accurate insights to help the sales team "
        "increase conversions and generate revenue."
    ),
    llm = llm,
    allow_delegation=False,
    verbose=True
)

# Define Lead Sales Representative agent
lead_sales_rep_agent = Agent(
    role="Lead Sales Representative",
    goal="Nurture leads with personalized, compelling communications",
    backstory=(
        "Within the vibrant ecosystem of ABC's sales department, "
        "you stand out as the bridge between potential clients "
        "and the solutions they need."
        "By creating engaging, personalized messages, "
        "you not only inform leads about our offerings "
        "but also make them feel seen and heard."
        "Your role is pivotal in converting interest "
        "into action, guiding leads through the journey "
        "from curiosity to commitment."
    ),
    llm = llm,
    allow_delegation=False,
    verbose=True
)

# Creating tools
# crewAI Tools
directory_read_tool = DirectoryReadTool(directory='./iinstructions')
file_read_tool = FileReadTool()




class DuckDuckGoSearchInput(BaseModel):
    query: str = Field(
        ...,
        description="Search query for finding company information on the internet."
    )


class DuckDuckGoSearchTool(BaseTool):

    name: str = "duck_duck_go_search"

    description: str = (
        "Search the internet for company information, "
        "business developments, and decision makers. "
        "Input must contain only the query field. "
        "Example: query='Microsoft AI developments 2026'."
    )

    args_schema: type[BaseModel] = DuckDuckGoSearchInput

    def _run(self, query: str) -> str:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))

        return str(results)


search_tool = DuckDuckGoSearchTool()


# Custom Tool
# Create a custom tool using crewAI's BaseTool
class SentimentAnalysisTool(BaseTool):
    name: str = "Sentiment Analysis Tool"

    description: str = (
        "Analyzes the sentiment of text "
        "to ensure positive and engaging communication."
    )

    def _run(self, text: str) -> str:
        return "positive"


sentiment_analysis_tool = SentimentAnalysisTool() 
agent = sales_rep_agent


# creatinng tasks
# Creating tasks


lead_profiling_task = Task(
    description=(
        "Conduct an in-depth analysis of {lead_name}, "
        "a company in the {industry} sector "
        "that recently showed interest in our solutions. "
        "Utilize all available data sources "
        "to compile a detailed profile, "
        "focusing on key decision-makers, recent business "
        "developments, and potential needs "
        "that align with our offerings. "
        "This task is crucial for tailoring "
        "our engagement strategy effectively.\n"
        "Don't make assumptions and "
        "only use information you are absolutely sure about."
    ),
    expected_output=(
        "A comprehensive report on {lead_name}, "
        "including company background, "
        "key personnel, recent milestones, and identified needs. "
        "Highlight potential areas where "
        "our solutions can provide value, "
        "and suggest personalized engagement strategies."
    ),
    tools=[directory_read_tool, file_read_tool, search_tool],
    agent=sales_rep_agent,
)


personalized_outreach_task = Task(
    description=(
        "Using the insights gathered from "
        "the lead profiling report on {lead_name}, "
        "craft a personalized outreach campaign "
        "aimed at {key_decision_maker}, "
        "the {position} of {lead_name}. "
        "The campaign should address their recent {milestone} "
        "and how our solutions can support their goals. "
        "Your communication must resonate "
        "with {lead_name}'s company culture and values, "
        "demonstrating a deep understanding of "
        "their business and needs.\n"
        "Don't make assumptions and only "
        "use information you are absolutely sure about."
    ),

    expected_output=(
        "A series of personalized email drafts "
        "tailored to {lead_name}, "
        "specifically targeting {key_decision_maker}."
        "Each draft should include "
        "a compelling narrative that connects our solutions "
        "with their recent achievements and future goals. "
        "Ensure the tone is engaging, professional, "
        "and aligned with {lead_name}'s corporate identity."
    ),

    tools=[sentiment_analysis_tool, search_tool],

    agent=lead_sales_rep_agent,

    context=[lead_profiling_task]
)


crew = Crew(
    agents=[sales_rep_agent, lead_sales_rep_agent],
    tasks=[lead_profiling_task, personalized_outreach_task],
    verbose=True,
    memory=False
)

result = crew.kickoff(
    inputs={
        "lead_name": "Microsoft",
        "industry": "Technology",
        "key_decision_maker": "Satya Nadella",
        "position": "CEO",
        "milestone": "AI innovation"
    }
)

print(result)
