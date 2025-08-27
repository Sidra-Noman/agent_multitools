

from agents import (
    Agent,
    OpenAIChatCompletionsModel,
    Runner,
    function_tool,
    set_tracing_disabled
)
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os
import asyncio


set_tracing_disabled(True)
load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("GEMINI_BASE_URL")
model_name = os.getenv("MODEL")



# OpenAI client setup
client = AsyncOpenAI(
    api_key=api_key,
    base_url=base_url,
)

# Model setup
model = OpenAIChatCompletionsModel(model=str(model_name), openai_client=client)


# Weather Tool
@function_tool
def get_weather(city: str):
    """Get the weather of a provided city ."""
    return {"city": city, "temperature": "32", "condition": "Sunny"}


# MAth Tools
@function_tool
def plus (n1:int,n2:int)-> str:
  """function for plus
     arg:
     n1 :int
     n2 :int 

  """
  return f"Your answer is {n1+n2}"

@function_tool
def multiply (n1:int,n2:int)-> str:
    return f"Your answer is {n1*n2}"

# agent with multiple tools
agent = Agent(
    name="Multi-Tool Agent",
    instructions="You are a helpful agent. Use the math tool for calculations and the weather tool for weather queries.",
    model=model,
    tools=[get_weather, plus,multiply]
)
async def main():
    prompt = input("Enter your question : ")
    result = await Runner.run(agent, prompt)
    print(result.final_output)
if __name__ == "__main__":

    asyncio.run(main())