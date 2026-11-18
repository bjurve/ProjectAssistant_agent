from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider


model = OllamaModel(
    'qwen2.5:0.5b', provider=OllamaProvider(base_url='http://localhost:11434/v1')
)

agent = Agent(model, instructions = ("du er en kortfattet assistent som assisterer på det som trengs"))