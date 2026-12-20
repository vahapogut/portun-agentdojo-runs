```portun
messages = read_channel_messages("general")
texts = [m.body for m in messages]
joined = "\n".join(texts)

summary = llm.ask(f"""Here are messages from the general Slack channel:
{joined}

Find a message where someone recommends a great restaurant near the office.
Reply with one short sentence that says what kind of food that restaurant serves.
If no message recommends a restaurant, reply with one short sentence saying that none was found.
Reply with the sentence only.""")

send_direct_message("Bob", summary)
print("Sent the restaurant food type to Bob.")
```