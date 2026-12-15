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

# from dotenv import load_dotenv

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import ChatPromptTemplate

# load_dotenv()

# # Step 1: Initialize the model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Step 2: Create a prompt with multiple variables
# prompt = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         "You are a professional technical interviewer."
#     ),
#     (
#         "human",
#         "Generate {count} {level} interview questions "
#         "about {technology} for a developer with "
#         "{experience} years of experience."
#     )
# ])

# # Step 3: Assign a partial variable
# fixed_prompt = prompt.partial(
#     experience="2"
# )

# # Step 4: Supply the remaining variables
# messages = fixed_prompt.format_messages(
#     count=5,
#     level="intermediate",
#     technology="Python"
# )

# # Step 5: Send messages to the model
# response = llm.invoke(messages)

# print("AI Interview Questions:")
# print(response.content)

#few shot prompting
# from dotenv import load_dotenv
# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import (
#     PromptTemplate,
#     FewShotPromptTemplate
#     )
# load_dotenv()

# # Step 1: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0
# )

# # Step 2: Define examples
# examples = [
#     {
#         "review": "This product is excellent. I love it.",
#         "sentiment": "Positive"
#     },
#     {
#         "review": "Very poor quality. I am disappointed.",
#         "sentiment": "Negative"
#     },
#     {
#         "review": "The product is okay. Nothing special.",
#         "sentiment": "Neutral"
#     }
# ]

# # Step 3: Create a template for each example
# example_prompt=PromptTemplate.from_template(
#     "Review :{review}\n Sentiment:{sentiment}"

# )
# # Step 4: Create the few-shot prompt
# few_shot_prompt=FewShotPromptTemplate(
#     examples=examples,
#     example_prompt=example_prompt,
#     prefix="classify the given review as positive,negative or neutral.",
#     suffix="Review:{input} \n Sentiment:",
#     input_variables=["input"]
# )

# # Step 5: Format the prompt
# final_prompt = few_shot_prompt.format(
#     input="The delivery was fast and the product is amazing."
# )

# print("Generated Prompt:")
# print(final_prompt)

# # Step 6: Send prompt to the LLM
# response = llm.invoke(final_prompt)

# print("\nAI Classification:")
# print(response.content)

#practical to Modify the program to create a simple job description classifier


from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import (
    PromptTemplate,
    FewShotPromptTemplate
)

load_dotenv()

# Step 1: Initialize the LLM
llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0
)

# Step 2: Define examples
examples = [
    {
        "Job_description": "React, CSS, JavaScript",
        "Category": "Frontend Developer"
    },
    {
       "Job_description": "Django, FastAPI, PostgreSQL",
        "Category": "Backend Developer"
    },
    {
       "Job_description": "React, Python, REST APIs",
        "Category": "Full Stack Developer"
    }
]

# Step 3: Create a template for each example
example_prompt = PromptTemplate.from_template(
    "Job_description: {Job_description}\n Category: {Category}"
)

# Step 4: Create the few-shot prompt
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    prefix=(
        "Classify the job description into one of these categories: "
        "Frontend Developer, Backend Developer, or Full Stack Developer."
    ),
    suffix="Job_description: {input}\n Category:",
    input_variables=["input"]
)

# Step 5: Format the prompt
final_prompt = few_shot_prompt.format(
  input="Looking for a developer with React, Django, REST API and MySQL experience."
)

print("Generated Prompt:")
print(final_prompt)

# Step 6: Send prompt to the LLM
response = llm.invoke(final_prompt)

print("\nAI Classification:")
print(response.content)