from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

from tools.math_tools import add_numbers


model = OllamaModel(
    'qwen3.5:2b', provider=OllamaProvider(base_url='http://localhost:11434/v1')
)

agent = Agent(
    model,
    instructions = ("du er en kortfattet assistent som er ekspert på å bruke definerte tools"),
    tools=[add_numbers]
    )