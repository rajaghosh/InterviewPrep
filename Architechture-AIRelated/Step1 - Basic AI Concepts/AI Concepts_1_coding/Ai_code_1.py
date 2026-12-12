import os
from typing import TypedDict, Annotated, List
import operator

from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.store.memory import InMemoryStore
from langgraph.store.base import BaseStore

# No API key: every LLM call goes through Claude Code (`claude -p`) using your Claude Code login.
# ChatClaudeCode (claudeCode_langchain.py, built on claudeCode_key.py) is a LangChain chat model,
# so it drops in where ChatOpenAI was. If Claude Code isn't found automatically, set CLAUDE_CLI to claude.exe.
from claudeCode_langchain import ChatClaudeCode
from claudeCode_key import ClaudeCodeError

# temperature=0 is not available: current Claude models reject it and Claude Code has no option for it.
# EFFORT ("low" | "medium" | "high" | "xhigh" | "max") controls how hard Claude thinks instead.
llm = ChatClaudeCode(model="claude-opus-5-5", effort="low")

# =====================================================================
# 1. DEFINE SHARED STATE (Short-Term Working Memory)
# =====================================================================
class OrchestrationState(TypedDict):
    # Appends messages sequentially as agents converse
    messages: Annotated[List[BaseMessage], operator.add]
    # Structured handoff field between Agent 1 and Agent 2
    supply_demand_report: str
    prioritized_plan: str

# =====================================================================
# 2. DEFINE AGENTS (Graph Nodes)
# =====================================================================
def supply_demand_agent(state: OrchestrationState, config: RunnableConfig, *, store: BaseStore):
    """Agent 1: Evaluates supply/demand and writes findings to state & long-term store."""
    user_id = config["configurable"].get("user_id", "default_org")
    
    # Retrieve historical context from Long-Term Memory (Store)
    namespace = ("supply_chain", user_id)
    past_records = store.search(namespace)
    history_context = "\n".join([f"- {item.value['summary']}" for item in past_records]) or "No prior history."

    prompt = [
        SystemMessage(content=(
            "You are a Supply & Demand Analyst Agent. Analyze the user's current stock and demand metrics. "
            "Identify deficits, surpluses, and risks. Keep it factual and structured.\n"
            f"Historical Context:\n{history_context}"
        )),
        *state["messages"]
    ]
    
    response = llm.invoke(prompt)
    report = response.content

    # Save key findings to Long-Term Memory for future runs/threads
    store.put(
        namespace, 
        key=f"report_{len(past_records) + 1}", 
        value={"summary": report[:200]} # Storing a concise summary
    )

    return {
        "messages": [response],
        "supply_demand_report": report
    }


def prioritization_agent(state: OrchestrationState, config: RunnableConfig, *, store: BaseStore):
    """Agent 2: Consumes Agent 1's report and creates a ranked action plan."""
    report = state["supply_demand_report"]
    
    prompt = [
        SystemMessage(content=(
            "You are an Operations Prioritization Agent. Review the Supply & Demand report provided below "
            "and rank the required actions into P1 (Critical/Immediate), P2 (High), and P3 (Monitor). "
            "Justify each priority based on stockout risk."
        )),
        HumanMessage(content=f"Supply & Demand Report:\n{report}")
    ]
    
    response = llm.invoke(prompt)
    
    return {
        "messages": [response],
        "prioritized_plan": response.content
    }

# =====================================================================
# 3. BUILD GRAPH & CONFIGURE MEMORY
# =====================================================================
builder = StateGraph(OrchestrationState)

builder.add_node("supply_demand_agent", supply_demand_agent)
builder.add_node("prioritization_agent", prioritization_agent)

# Sequential Orchestration Flow
builder.add_edge(START, "supply_demand_agent")
builder.add_edge("supply_demand_agent", "prioritization_agent")
builder.add_edge("prioritization_agent", END)

# Initialize Memory Systems
short_term_memory = MemorySaver()  # Tracks state within a single thread_id
long_term_memory = InMemoryStore() # Shares data across different thread_ids

# Compile the multi-agent system
app = builder.compile(
    checkpointer=short_term_memory,
    store=long_term_memory
)

# =====================================================================
# 4. RUN THE ORCHESTRATION
# =====================================================================
if __name__ == "__main__":
    # Thread 1: Initial supply/demand check
    config_thread_1 = {"configurable": {"thread_id": "session_101", "user_id": "warehouse_north"}}
    
    input_data = {
        "messages": [
            HumanMessage(content=(
                "Current Inventory: Item A = 50 units (Demand: 200/week), "
                "Item B = 1,200 units (Demand: 100/week), "
                "Item C = 80 units (Demand: 95/week, 3-week supplier lead time)."
            ))
        ]
    }

    print("--- RUNNING SESSION 101 ---")
    result = app.invoke(input_data, config=config_thread_1)
    
    print("\n[Agent 1 - Supply & Demand Report]:")
    print(result["supply_demand_report"])
    
    print("\n[Agent 2 - Prioritized Action Plan]:")
    print(result["prioritized_plan"])

    # Thread 2: New session, demonstrating Long-Term Memory recall
    config_thread_2 = {"configurable": {"thread_id": "session_102", "user_id": "warehouse_north"}}
    follow_up = {
        "messages": [HumanMessage(content="Update: Item A received 100 emergency units. Re-evaluate.")]
    }
    
    print("\n--- RUNNING SESSION 102 (With Long-Term Memory) ---")
    result_2 = app.invoke(follow_up, config=config_thread_2)
    print("\n[Agent 2 - Updated Priorities]:")
    print(result_2["prioritized_plan"])
