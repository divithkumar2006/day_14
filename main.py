
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, START, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


# LOAD API KEY
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Google API key missing. Check your .env file.")


# TOOL 1: RAG SEARCH
@tool
def rag_search(question: str) -> str:
    """Search sample information about government schemes."""

    documents = {
        "pm-kisan": "PM-KISAN provides eligible farmer families Rs. 6000 per year in three instalments.",
        "eligibility": "Scheme eligibility depends on official government rules.",
        "scholarship": "Scholarship schemes provide financial support to eligible students."
    }

    question = question.lower()

    for keyword, answer in documents.items():
        if keyword in question:
            return answer

    return "No matching information found in the sample documents."


# TOOL 2: TICKET LOOKUP WITH HUMAN APPROVAL
@tool
def ticket_lookup(ticket_id: int) -> str:
    """Look up a sample support ticket after human approval."""

    approval = interrupt({
        "message": "Human approval required before ticket lookup.",
        "ticket_id": ticket_id
    })

    if str(approval).strip().lower() != "yes":
        return "Ticket lookup rejected by human."

    tickets = {
        101: "Ticket 101: Application status enquiry.",
        102: "Ticket 102: Document verification enquiry.",
        103: "Ticket 103: Payment status enquiry."
    }

    return tickets.get(ticket_id, "Ticket not found.")


# TOOL 3: CALCULATOR
@tool
def calculator(a: float, b: float, operation: str) -> str:
    """Perform addition, subtraction, multiplication or division."""

    if operation == "add":
        result = a + b

    elif operation == "subtract":
        result = a - b

    elif operation == "multiply":
        result = a * b

    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero."

        result = a / b

    else:
        return "Invalid operation."

    return f"Result: {result}"


# REGISTER TOOLS
tools = [rag_search, ticket_lookup, calculator]


# CONNECT GEMINI MODEL
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)

llm_with_tools = llm.bind_tools(tools)


# AGENT NODE
def agent(state: MessagesState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


# CREATE STATE GRAPH
builder = StateGraph(MessagesState)

builder.add_node("agent", agent)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")


# ADD MEMORY
memory = InMemorySaver()

graph = builder.compile(checkpointer=memory)


# CONFIGURATION
config = {
    "configurable": {
        "thread_id": "langgraph-agent-1"
    },
    "recursion_limit": 10
}


# FORMAT MODEL RESPONSE
def display_content(content):

    if isinstance(content, list):
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                print(item.get("text", ""))
            else:
                print(item)
    else:
        print(content)


# RUN AGENT
print("\n===== LANGGRAPH AI AGENT =====")
print("Three tools are ready.")
print("Execution limit: 10 steps.")
print("Type exit to stop.")


while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Agent stopped.")
        break

    if not question:
        print("Please enter a question.")
        continue

    try:

        result = graph.invoke(
            {"messages": [HumanMessage(content=question)]},
            config=config
        )

        # HUMAN APPROVAL
        while result.get("__interrupt__"):

            for item in result["__interrupt__"]:
                print("\nHUMAN APPROVAL REQUIRED")
                print(item.value)

            approval = input(
                "\nApprove? Type yes or no: "
            ).strip().lower()

            while approval not in ("yes", "no"):
                print("Please type only yes or no.")
                approval = input(
                    "Approve? Type yes or no: "
                ).strip().lower()

            result = graph.invoke(
                Command(resume=approval),
                config=config
            )

        # DISPLAY FINAL ANSWER
        print("\nAgent:")
        display_content(result["messages"][-1].content)

        # DISPLAY STATE TRACE
        print("\n===== STATE TRACE =====")

        saved_state = graph.get_state(config)

        for message in saved_state.values["messages"]:

            print("\nMessage type:", type(message).__name__)

            if getattr(message, "tool_calls", None):
                for call in message.tool_calls:
                    print("Tool called:", call["name"])

            if message.content:
                print("Content:", end=" ")
                display_content(message.content)

        print("\n=======================")

    except Exception as error:
        print("\nError:", error)
