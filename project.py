from typing import TypedDict, List

from langchain_core.messages import HumanMessage, AIMessage
#from langchain_community.chat_models import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
#from langchain.tools.python.tool import PythonREPLTool
from langchain_experimental.tools import PythonREPLTool
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage





from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    messages: List


#from langchain_ollama import ChatOllama

from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma3:1b",
    temperature=0
)


search_tool = DuckDuckGoSearchRun()
python_tool = PythonREPLTool()

def agent_node(state: AgentState):
    response = llm.invoke(state["messages"])
    return {"messages": state["messages"] + [response]}


def search_node(state: AgentState):
    last_message = state["messages"][-1]
    query = last_message.tool_calls[0]["args"]["query"]

    result = search_tool.invoke(query)

    return {
        "messages": state["messages"]
        + [AIMessage(content=f"Search result:\n{result}")]
    }


def python_node(state: AgentState):
    last_message = state["messages"][-1]
    code = last_message.tool_calls[0]["args"]["code"]

    result = python_tool.invoke(code)

    return {
        "messages": state["messages"]
        + [AIMessage(content=f"Python output:\n{result}")]
    }

def route_tools(state: AgentState):
    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        tool_name = last_message.tool_calls[0]["name"]

        if tool_name == "duckduckgo_search":
            return "search"
        elif tool_name == "python_repl":
            return "python"

    return END


graph = StateGraph(AgentState)

graph.add_node("agent", agent_node)
graph.add_node("search", search_node)
graph.add_node("python", python_node)

graph.set_entry_point("agent")

graph.add_conditional_edges(
    "agent",
    route_tools,
    {
        "search": "search",
        "python": "python",
        END: END
    }
)

graph.add_edge("search", "agent")
graph.add_edge("python", "agent")

app = graph.compile()

print("🧠 Free LangGraph Agent (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    result = app.invoke({
        "messages": [HumanMessage(content=user_input)]
    })

    print("\nAgent:", result["messages"][-1].content)
    print("-" * 60)

def run_agent(user_input: str):
    result = app.invoke({
        "messages": [HumanMessage(content=user_input)]
    })
    return result["messages"][-1].content
