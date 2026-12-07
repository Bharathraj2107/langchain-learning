from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatOpenRouter(
    model="openrouter/free",
    temperature=0.3
)

# Send a message to the LLM
response = llm.invoke(
    "Explain what LangChain is in simple terms."
)

# Print the response
print(response.content)