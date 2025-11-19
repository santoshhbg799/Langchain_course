from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

# Define the function tool
@tool
def triple_number(number: float) -> float:
    """
    param number: a number to be tripled
    return: the tripled input number
    """
    return number * 3

# Initialize Tavily search tool
#tavily_tool = TavilySearchResults(max_results=1)
tavily_tool = TavilySearch(max_results=1)

# Register tools
tools = [tavily_tool, triple_number]

# Bind tools to the LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools(tools)

