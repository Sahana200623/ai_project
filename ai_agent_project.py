import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()


from langchain.agents import create_agent

from pydantic import BaseModel
from langchain_core.output_parsers import PydanticOutputParser

llm_model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.1,
    max_tokens=1000,
    timeout=30
)

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# Tool 1 - Wikipedia Search
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

wikipedia_tool = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(description="This is a tool to search topics in Wikipedia"))


# Tool 2 - DuckDuckGo Search
from langchain_community.tools import DuckDuckGoSearchRun

duckduckgo_tool = DuckDuckGoSearchRun(description="This is a tool to search the web news")


# Tool 3 - Save to Text File
from langchain.tools import tool
from datetime import datetime

@tool
def save_to_txt(data: str, filename: str = "research_output.txt"):
    """This is a tool to save the summary into a text file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)
    
    return f"Data successfully saved to {filename}"


# Main Code

system_prompt = f"""You are a research assistant that will help generate a research paper.
Answer the user query and use neccessary tools.
The summary MUST be at least 400 words.
Do NOT stop early.
Include:
- Overview
- Architecture
- Advantages
- Disadvantages
- Real-world use cases

Use tools to gather information.
Return ONLY the structured output. {parser.get_format_instructions()}"""

agent = create_agent(
    model=llm_model,
    tools=[duckduckgo_tool, wikipedia_tool, save_to_txt],
    system_prompt=system_prompt,
    response_format=ResearchResponse)

query = input("What do you wanna do?")

for step in agent.stream(
    {"messages": [{"role": "user", "content": query}]},
    stream_mode="values",
):
    step["messages"][-1].pretty_print()
