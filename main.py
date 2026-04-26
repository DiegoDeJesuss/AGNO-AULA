from agno.agent import Agent
from agno.models.google import Gemini

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Gemini(
        id="gemini-2.5-flash" # Você pode alterar para "gemini-2.0-flash" ou outro de sua preferência
    )
)

agent.print_response("What is the capital of France?")