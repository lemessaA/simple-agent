from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from tavily import TavilyClient




# defines tools
tools = [TavilySearchResults(max_results=2)]

tavily_client = TavilyClient(api_key="tvly-YOUR_API_KEY")
# Init model
model = ChatOpenAI(model="gpt-4o", temperature=0)

# Create agent with persistance (Memory)

checkpointer = InMemorySaver()
app = create_agent(model, tools, checkpointer=checkpointer)