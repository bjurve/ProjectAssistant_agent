from agent import agent

result = agent.run_sync("hva er 2+2?")

print(result.output)

print(result.all_messages())