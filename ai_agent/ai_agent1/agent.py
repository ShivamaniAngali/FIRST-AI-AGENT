from google.adk.agents import Agent
from google.adk.models import Gemini

root_agent = Agent(
    name="FARADAY",
    model=Gemini(model="gemini-2.5-flash"),
    description="Root agent",
    instruction="You are a helpful assistant."
)