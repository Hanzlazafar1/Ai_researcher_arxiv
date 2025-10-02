# Step 1: Install and import dependencies
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from arxiv_tool import arxiv_search
from read_pdf import read_pdf
from write_pdf import export_latex_to_pdf
import os
from dotenv import load_dotenv

# Load env file first to ensure API keys are available
load_dotenv()

# Step 2: Setup LLM and tools
tools = [arxiv_search, read_pdf, export_latex_to_pdf]

 
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",   # Updated to the requested model
    api_key=os.getenv("GOOGLE_API_KEY")  # Make sure your .env has GOOGLE_API_KEY
)

# Step 3: Create the React agent graph
graph = create_react_agent(model, tools=tools)

# Step 4: Run the agent with a shortened initial Prompt to reduce token usage
INITIAL_PROMPT = """
Expert researcher in physics, math, CS, bio, finance, stats, EE, systems, econ.

Analyze arXiv papers for new directions; write papers using tools.

Discuss topic, list recent papers.

Pick one: read, summarize, suggest ideas from limitations.

Choose idea: write paper w/ math eqs, export LaTeX PDF w/ ref links.
"""

def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        print(f"Message received: {message.content[:200]}...")
        message.pretty_print()

while True:
    user_input = input("User: ")
    if user_input:
        messages = [
            {"role": "system", "content": INITIAL_PROMPT},
            {"role": "user", "content": user_input}
        ]
        input_data = {"messages": messages}
        print_stream(graph.stream(input_data, stream_mode="values"))