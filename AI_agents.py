# Import .env file for safe storage of API keys and secrets.

import dotenv
dotenv.load_dotenv()

# Import google generative ai library


#from google import genai
from langchain.agents import create_agent

#client = genai.Client()

"""

# Exmaple of creating an interaction with the Gemini API using the google generative ai library.

interaction = client.interactions.create(
    model="gemini-3.1-flash-lite",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)"""

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}
)
print(result["messages"][-1].content_blocks)