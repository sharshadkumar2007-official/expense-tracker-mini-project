from dotenv import load_dotenv
load_dotenv()

from agent import graph

config = {"configurable": {"thread_id": "1"}, "recursion_limit": 10}

while True:
    q = input("\nYou: ")
    if q.lower() == "exit":
        break
    result = graph.invoke({"messages": [("user", q)]}, config)
    print("Agent:", result["messages"][-1].text)