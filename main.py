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

# from dotenv import load_dotenv
# from langchain_openrouter import ChatOpenRouter

# load_dotenv()

# # Configure the model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.9,
#     max_tokens=300
# )

# # Ask a question
# response = llm.invoke(
#     "Explain Artificial Intelligence in simple words."
# )

# print("Generated Response:")
# print(response.content)

# print("\nResponse Type:")
# print(type(response))

# print("\nUsage Metadata:")
# print(response.usage_metadata)

#day-4 Prompt Engineering with LangChain.

# from dotenv import load_dotenv

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import PromptTemplate

# load_dotenv()

# # Step 1: Initialize the model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Step 2: Create a prompt template
# prompt = PromptTemplate.from_template(
#     "Explain {topic} in simple words with one practical example."
# )

# # Step 3: Insert a value into the template
# final_prompt = prompt.format(
#     topic="Python decorators"
# )

# print("Generated Prompt:")
# print(final_prompt)

# # Step 4: Send the formatted prompt to the LLM
# response = llm.invoke(final_prompt)

# print("\nLLM Response:")
# print(response.content)

#Chat prompt template

# from dotenv import load_dotenv

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import ChatPromptTemplate

# load_dotenv()

# # Step 1: Initialize the model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Step 2: Create a chat prompt template
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an experienced {role} developer. Explain concepts simply."),
#     ("human", "Explain {topic} with a practical example.")
# ])

# # Step 3: Insert values into the template
# messages = prompt.format_messages(
#     role="Python",
#     topic="Decorators"
# )

# # Step 4: Display the generated messages
# print("Formatted Messages:")
# for message in messages:
#     print(message)

# # Step 5: Send messages to the LLM
# response = llm.invoke(messages)

# print("\nAI Response:")
# print(response.content)
#You don't want to pass experience every time.

#Instead, you can assign a default value to that variable using partial().

from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Step 1: Initialize the model
llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0.3
)

# Step 2: Create a prompt with multiple variables
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a professional technical interviewer."
    ),
    (
        "human",
        "Generate {count} {level} interview questions "
        "about {technology} for a developer with "
        "{experience} years of experience."
    )
])

# Step 3: Assign a partial variable
fixed_prompt = prompt.partial(
    experience="2"
)

# Step 4: Supply the remaining variables
messages = fixed_prompt.format_messages(
    count=5,
    level="intermediate",
    technology="Python"
)

# Step 5: Send messages to the model
response = llm.invoke(messages)

print("AI Interview Questions:")
print(response.content)