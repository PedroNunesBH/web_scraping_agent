from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent

from core.settings import settings

model = ChatOpenAI(model=settings.MODEL, api_key=settings.OPENAI_API_KEY)
memory = MemorySaver()

config = {"configurable": {"thread_id": "1"}}
agent_executor = create_react_agent(model=model, tools=[], checkpointer=memory)

while True:
    input_message = {"role": "user", "content": input("Enter: ")}
    for step in agent_executor.stream(
        {"messages": [input_message]}, config, stream_mode="values"
    ):
        step["messages"][-1].pretty_print()
