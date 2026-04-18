from google.adk.agents import Agent
import dotenv
from google.adk.models.lite_llm import LiteLlm
import os

dotenv.load_dotenv()
openrouter_model = LiteLlm(model='openrouter/nvidia/nemotron-3-super-120b-a12b:free',
                           api_key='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')

root_agent = Agent(
    model=openrouter_model,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
