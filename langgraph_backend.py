from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal, Annotated
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from dotenv import load_dotenv
from langgraph.graph.message import add_messages  #reducer--> tells langgraph to append new messages in the ChatSate instead of replacing 
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver #in memory checkpointer, saves the state in RAM

load_dotenv()

model=ChatGroq(model="openai/gpt-oss-120b")

class ChatState(TypedDict):

  messages: Annotated[list[BaseMessage], add_messages]

def generate_response(state: ChatState):
  response= model.invoke(state['messages'])
  return {
    'messages': [response]
  }

graph=StateGraph(ChatState)
graph.add_node('generate_response', generate_response)
graph.add_edge(START, 'generate_response')
graph.add_edge('generate_response', END)
checkpointer=InMemorySaver() #creating a checkpointer 
chatbot= graph.compile(checkpointer=checkpointer) 