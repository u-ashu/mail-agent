from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
from langchain.messages import ToolMessage,HumanMessage,SystemMessage

from tools import send_email,get_email 

# LLM
llm = ChatMistralAI(model="mistral-tiny",max_retries=5)

tools = {
    "send_email": send_email,
    "get_email":get_email
    }
llm_with_tools = llm.bind_tools([send_email,get_email])

messages = []
messages.append(
    SystemMessage(content="You are an assistant that sends emails using tools when needed.")
)

# user input
user = input("You: ")
messages.append(HumanMessage(content=user))

# first LLM call
# result = llm_with_tools.invoke(messages)

# handle tool call

while True:
    result = llm_with_tools.invoke(messages)
    
    # if no tool call -> final answer 
    
    if not result.tool_calls:
        print("Agent:",result.content)
        break
    
    # handling tool call
    tool_call = result.tool_calls[0]
    
    tool_name = tool_call["name"]
    tool_args = tool_call["args"]
    # append assistant message 
    messages.append(result)
    
    
    tool_result = tools[tool_name].invoke(tool_args)
    
    messages.append(
        ToolMessage(
            content = tool_result,
            tool_call_id = tool_call["id"],
               
        )
    )
