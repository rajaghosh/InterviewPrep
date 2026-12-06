from typing import TypedDict, List
from langgraph.grapgh import StateGraph, END

# Define the shared State
class PLanningState(TypedDict):
	query: str				# The original user query
	tasks: List[str]		# Sub-tasks created by the Planning LLM (Node A)
	results: List[str]		# Results from running each task (Node B)
	response: str			# Final answer from the Response LLM


#----------------------------------
# 3. Node A - Planning LLM
#	 Break the query into a list of sub-tasks
#----------------------------------
def planning_node(state: PlanningState) -> PlanningState:
	print("\n[Node A] Planning LLM - decomposing query into tasks......")

	prompt = f"""You are a planning assistant. Break the following query into 3-5 clear, spefific
	sub-tasks that can each be answered independently.

	Query: {state['query']}
	Respond with ONLY a numbered list, one task per line. No extra commentary."""

	response = llm.invoke(prompt)
	raw = response.content

	# Parse the numbered list into a python list
	tasks = []
	for line in raw.strip().split("\n"):
		line = line.strip()
		if line and line[0].isdigit():
			#Remove leading "1. " or "1) "
			task = line.split(".", 1)[-1].split(")", 1)[-1].strip()
			tasks.append(task)

	print(f" -> {len(tasks)} tasks created")
	for i, t in enumerate(tasks,1):
		print(f"    {i}. {t}")

	return {**state, "tasks": tasks}


#-------------------------------------------------
#4. Node B - Task Execution LLM
#	Run each sub-task and collect results
#-------------------------------------------------

def task_execution_node(state: PlanningState) -> PlanningState:
	print("\n[Node B] Task LLM - running each task...")

	result = []
	for i, task in enumerate(state["tasks"],1):
		print(f" -> Running task {i}: {task}")

		prompt = f"""Answer this specific sub-task concisely (2-4 sentences max):
				Task: {task}
				Context (original query): {state['query']}"""

		response = llm.invoke(prompt)
		result.append(f"Task {i} - {task}:\n {response.contebnt.strip()}")

	print(f"  All {len(results)} tasks completed")
	return {**state, "results": results}




#-----------------------------------------------------
#5. Node - Final Response LLM
#	Combine context + query -> final answer
#-----------------------------------------------------


def response_node(state: PlanningState) -> PlanningState :
	print("\n[Node ] Final LLM - synthesizing response...")

	context = "\n\n".join(state["results"])

	prompt = f"""You are a helpful assistant. Using the research below, write a clear and cohesive 
			answer to the original query.
			Original Query: {state['query']}
			Research Query: {context}
			Write a well-structured final answer."""

	response = llm.invoke(prompt)
	print(" Final response gebnerated")
	return {**state, "response": response.content}


# Creating the agent
graph = StateGraph(PlanningState)

# Add nodes (matching the diagram boxes)
graph.add_node("planning_agent",	planning_node)			# LLM A
graph.add_node("task_execution",	task_execution_node)	# LLM B
graph.add_node("final_response",	response_node)			# Final LLM

# Add edges (the arrows in the diagram)
graph.set_entry_point("planning_agent")
graph.add_edge("planning_agent", "task_execution)
graph.add_edge("task_execution", "final_response")
graph.add_edge("final_response", END)

planning_agent = graph.compile()
planning_agent


# Running the agent
query = "Write a scientific report about Chihuahuas"

initial_state: PlanningState = {
	"query":	query,
	"tasks":	[],
	"results":	[],
	"response": "",
}

response = planning_agent.invoke(initial_state)


print(response['response'])

===========

#For creating supervisor agent
from langgraph_supervisor import create_supervisor

# Defining the tools for the agent
def add(a: float, b: float) -> float:
	return a+b

def multiply(a: float, b: float) -> float:
	return a*b

def web_search(query: str) -> str:
	"""Search the web for information."""

	return (
		"Here are the headcounts for each of the FAANG companies in 2024:\n"
		"**********************"
	)

# Agent
math_agent = create_agent(
	model = llm,
	tool  = [add, multiply],
	name = "math_expert",
	system_prompt="You are a math expert. Always use one tool at a time"
)

research_agent = create_agent(
	model = llm,
	tools = [websearch],
	name = "research_expert"
	system_prompt = "You are a world class researcher with access to web search. "
)

# Create supervisor workflow
workflow = create_supervisor(
	[research_agent, math_agent],
	model = llm,
	prompt = (
		"you are a team supervisor managig a research expert and a math expert. "
		"for current events, use research_expert"
		"for math problems, use math_expert"
	)
)

supervisor = workflow.compile()
supervisor


# Running the supervisor agent
response = supervisor.invoke({"messages" : "What is the total headcount of all the FAANG companies in 2024? "})

for message in response["messages"]:
	message.pretty_print()


