from agent import agent


result = agent.run_sync("bruk verktøyer add_numbers og regn ut 234 + 213")

print(result.output)

print(result.all_messages())