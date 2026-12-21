import streamlit as st 
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# a session state is a dictionary whose values dont get wiped out if the script runs again (when user presses enter)
if 'message_history' not in st.session_state:
  st.session_state['message_history']=[]

config= {'configurable': {'thread_id': '1'}}

for message in st.session_state['message_history']:
  with st.chat_message(message['role']):
    st.text(message['content'])

user_input=st.chat_input()

if user_input:

  st.session_state['message_history'].append({'role': 'user', 'content': user_input})
  with st.chat_message('user'):
    st.text(user_input)

  response=chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=config)
  #the response is the state (dict) with the updated values

  ai_response=response['messages'][-1].content  
  st.session_state['message_history'].append({'role': 'assistant', 'content': ai_response})
  with st.chat_message('assistant'):
    st.text(ai_response)

  
    