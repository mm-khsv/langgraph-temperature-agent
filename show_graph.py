from graph import create_graph
from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()
graph = create_graph(checkpointer)
png = graph.get_graph().draw_mermaid_png()

with open("graph.png", "wb") as f:
    f.write(png)

print("Graph saved as graph.png")