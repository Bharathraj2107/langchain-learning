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


# from dotenv import load_dotenv

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import (
#     PromptTemplate,
#     FewShotPromptTemplate
# )

# load_dotenv()

# # Step 1: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0
# )

# # Step 2: Define examples
# examples = [
#     {
#         "Job_description": "React, CSS, JavaScript",
#         "Category": "Frontend Developer"
#     },
#     {
#        "Job_description": "Django, FastAPI, PostgreSQL",
#         "Category": "Backend Developer"
#     },
#     {
#        "Job_description": "React, Python, REST APIs",
#         "Category": "Full Stack Developer"
#     }
# ]

# # Step 3: Create a template for each example
# example_prompt = PromptTemplate.from_template(
#     "Job_description: {Job_description}\n Category: {Category}"
# )

# # Step 4: Create the few-shot prompt
# few_shot_prompt = FewShotPromptTemplate(
#     examples=examples,
#     example_prompt=example_prompt,
#     prefix=(
#         "Classify the job description into one of these categories: "
#         "Frontend Developer, Backend Developer, or Full Stack Developer."
#     ),
#     suffix="Job_description: {input}\n Category:",
#     input_variables=["input"]
# )

# # Step 5: Format the prompt
# final_prompt = few_shot_prompt.format(
#   input="Looking for a developer with React, Django, REST API and MySQL experience."
# )

# print("Generated Prompt:")
# print(final_prompt)

# # Step 6: Send prompt to the LLM
# response = llm.invoke(final_prompt)

# print("\nAI Classification:")
# print(response.content)

#StrOutputParser converts an LLM response (AIMessage) into a plain Python string (str).

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv

# load_dotenv()

# # Step 1: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Step 2: Create a prompt
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a Python programming tutor."),
#     ("human", "Explain {topic} in simple words with one example.")
# ])

# # Step 3: Generate messages
# messages = prompt.format_messages(
#     topic="Python decorators"
# )

# # Step 4: Get the LLM response
# response = llm.invoke(messages)

# print("Before parsing:")
# print(type(response))

# # Step 5: Initialize the output parser
# parser = StrOutputParser()

# # Step 6: Convert AIMessage into a string
# result = parser.invoke(response)

# print("\nAfter parsing:")
# print(type(result))

# print("\nFinal Output:")
# print(result)

#JsonOutputParser is a LangChain output parser that helps parse JSON-formatted model responses into Python dictionaries or other JSON-compatible structures.

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.output_parsers import JsonOutputParser
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv

# load_dotenv()

# # Step 1: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.1
# )

# # Step 2: Initialize the JSON parser
# parser = JsonOutputParser()

# # Step 3: Create the prompt
# prompt = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         "You are a job classification assistant. "
#         "Return only valid JSON without Markdown code fences."
#     ),
#     (
#         "human",
#         """Analyze this job description:

#         {job_description}

#         Return a JSON object with these fields:
#         - category
#         - technologies
#         - reason

#         {format_instructions}
#         """
#     )
# ])

# # Step 4: Get formatting instructions from parser
# format_instructions = parser.get_format_instructions()

# # Step 5: Generate the final messages
# messages = prompt.format_messages(
#     job_description=(
#         "Looking for a developer with React, Python, "
#         "Django, REST APIs and MySQL experience."
#     ),
#     format_instructions=format_instructions
# )

# # Step 6: Get response from LLM
# response = llm.invoke(messages)

# print("Before parsing:")
# print(type(response))

# # Step 7: Parse the response
# result = parser.invoke(response)

# print("\nAfter parsing:")
# print(type(result))

# print("\nComplete JSON result:")
# print(result)

# # Step 8: Access individual fields
# print("\nCategory:", result["category"])
# print("Technologies:", result["technologies"])
# print("Reason:", result["reason"])

# Pydantic is a Python library used for data validation and parsing using Python type annotations.

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser
# from pydantic import BaseModel, Field
# from dotenv import load_dotenv

# load_dotenv()

# # Step 1: Define the expected output structure
# class JobDetails(BaseModel):
#     category: str = Field(description="Job role category")
#     experience: int = Field(description="Required years of experience")
#     technologies: list[str] = Field(
#         description="Technologies required for the job"
#     )

# # Step 2: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.1
# )

# # Step 3: Initialize the parser
# parser = PydanticOutputParser(
#     pydantic_object=JobDetails
# )

# # Step 4: Create the prompt
# prompt = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         "You are a job description analysis assistant. "
#         "Return accurate information based on the given description."
#     ),
#     (
#         "human",
#         """Analyze this job description:

#         {job_description}

#         {format_instructions}
#         """
#     )
# ])

# # Step 5: Get formatting instructions
# format_instructions = parser.get_format_instructions()

# # Step 6: Generate messages
# messages = prompt.format_messages(
#     job_description="""
#     We need a Python backend developer with 2 years of experience.
#     The candidate should know FastAPI, PostgreSQL, Docker
#     and REST API development.
#     """,
#     format_instructions=format_instructions
# )

# # Step 7: Get LLM response
# response = llm.invoke(messages)

# print("Before parsing:")
# print(type(response))

# # Step 8: Parse and validate the response
# result = parser.invoke(response)

# print("\nAfter parsing:")
# print(type(result))

# print("\nValidated result:")
# print(result)

# # Step 9: Access individual fields
# print("\nCategory:", result.category)
# print("Experience:", result.experience)
# print("Technologies:", result.technologies)

#It allows you to combine different LangChain components into reusable processing pipelines called chains.

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv

# load_dotenv()

# # Step 1: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Step 2: Create a prompt template
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an experienced Python developer."),
#     ("human", "Explain {topic} in simple words with one example.")
# ])

# # Step 3: Initialize the output parser
# parser = StrOutputParser()

# # Step 4: Create an LCEL chain
# chain = prompt | llm | parser

# # Step 5: Execute the chain
# result = chain.invoke({
#     "topic": "REST API development using FastAPI"
# })
# result=str(result)

# # Step 6: Display the result
# print("Output type:", type(result))
# print("\nFinal response:")
# print(result)

#RunnableSequence is the mechanism that executes these components sequentially.invoke,batch,stream,ainvoke.

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv

# load_dotenv()

# # Step 1: Initialize the LLM
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # Step 2: Create a prompt template
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an experienced Python developer."),
#     ("human", "Explain {topic} in simple words with one example.")
# ])

# # Step 3: Initialize the output parser
# parser = StrOutputParser()

# # Step 4: Create an LCEL chain
# chain = prompt | llm | parser

# topics = [
#     {"topic": "Python decorators"},
#     {"topic": "FastAPI dependency injection"},
#     {"topic": "REST API authentication"}
# ]

# results = chain.batch(topics)

# for topic, result in zip(topics, results):
#     print("\nTopic:", topic["topic"])
#     print("-" * 50)
#     print(result)
#     print("=" * 60)

#stream


# from dotenv import load_dotenv

# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# load_dotenv()

# # 1. Initialize the model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # 2. Create the prompt
# prompt = PromptTemplate.from_template(
#     "Explain {topic} in simple words with one practical example."
# )

# # 3. Create the output parser
# parser = StrOutputParser()

# # 4. Create the LCEL chain
# chain = prompt | llm | parser

# # 5. Stream the response
# for chunk in chain.stream({"topic": "REST API authentication"}):
#     print(chunk, end="", flush=True)

#ainvoke -> how asynchronous execution helps applications handle multiple requests without blocking while waiting for an LLM response.

# import asyncio

# from dotenv import load_dotenv
# from langchain_openrouter import ChatOpenRouter
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# load_dotenv()

# # 1. Initialize the model
# llm = ChatOpenRouter(
#     model="openrouter/free",
#     temperature=0.3
# )

# # 2. Create prompt
# prompt = PromptTemplate.from_template(
#     "Explain {topic} in simple words with one practical example."
# )

# # 3. Create parser
# parser = StrOutputParser()

# # 4. Create chain
# chain = prompt | llm | parser


# # 5. Create asynchronous function
# async def main():

#     response = await chain.ainvoke({
#         "topic": "FastAPI dependency injection"
#     })

#     print(response)


# # 6. Run asynchronous function
# asyncio.run(main())

#runnabel parallel

from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

# 1. Initialize model
llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0.3
)

parser = StrOutputParser()

# 2. Create three prompts
skills_prompt = PromptTemplate.from_template(
    "Extract the technical skills from this resume: {resume}"
)

experience_prompt = PromptTemplate.from_template(
    "Summarise the candidate's experience from this resume: {resume}"
)

roles_prompt = PromptTemplate.from_template(
    "Suggest three suitable job roles based on this resume: {resume}"
)

# 3. Create individual chains
skills_chain = skills_prompt | llm | parser

experience_chain = experience_prompt | llm | parser

roles_chain = roles_prompt | llm | parser

# 4. Create RunnableParallel
parallel_chain = RunnableParallel(
    skills=skills_chain,
    experience=experience_chain,
    job_roles=roles_chain
)

# 5. Provide input
resume_text = """
I am a Full Stack Developer with 2 years of experience.
I have worked with Python, React, Django, FastAPI,
REST APIs, MySQL and JavaScript.
I have also built AI applications using LangChain,
RAG, LLMs and ChromaDB.
"""

# 6. Execute all three chains
result = parallel_chain.invoke({
    "resume": resume_text
})

# 7. Display results
print("\nTECHNICAL SKILLS")
print(result["skills"])

print("\nEXPERIENCE SUMMARY")
print(result["experience"])

print("\nSUGGESTED JOB ROLES")
print(result["job_roles"])
