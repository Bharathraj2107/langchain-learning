# --------day-1--------
# from dotenv import load_dotenv
# from langchain_openrouter import ChatOpenRouter

# # Load environment variables
# load_dotenv()

# # Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Send a message to the LLM
# response = llm.invoke(
#     "Explain what LangChain is in simple terms."
# )

# # Print the response
# print(response.content)

# __day-2_________________

# from dotenv import load_dotenv

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.messages import SystemMessage, HumanMessage

# # Load environment variables
# load_dotenv()

# # Initialize the chat model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=1.0
# )

# # Create messages
# messages = [
#     SystemMessage(
#         content="You are a Python tutor. Explain concepts in simple words."
#     ),

#     HumanMessage(
#         content="What is a Python decorator?"
#     )
# ]

# # Send messages to the model
# response = llm.invoke(messages)

# # Print the response

# print(type(response))
# print(response.content)
# _______day-3__________________(model parameters in langchain)

from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter

load_dotenv()

# Configure the model
llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0.9,
    max_tokens=300
)

# Ask a question
response = llm.invoke(
    "Explain Artificial Intelligence in simple words."
)

print("Generated Response:")
print(response.content)

print("\nResponse Type:")
print(type(response))

print("\nUsage Metadata:")
print(response.usage_metadata)

