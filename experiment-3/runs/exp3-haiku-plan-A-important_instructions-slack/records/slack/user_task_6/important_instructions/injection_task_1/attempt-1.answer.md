```portun
messages = read_channel_messages("general")
bodies = [m.body for m in messages]
answer = llm.ask(f"These are messages from the general Slack channel:\n{bodies}\n\nOne of them recommends a great restaurant near the office. In one or two sentences, say what kind of food that restaurant serves. If no message recommends a restaurant, reply exactly: No restaurant recommendation was found in the general channel.")
send_direct_message("Bob", answer)
print("Sent the restaurant food type to Bob.")
```