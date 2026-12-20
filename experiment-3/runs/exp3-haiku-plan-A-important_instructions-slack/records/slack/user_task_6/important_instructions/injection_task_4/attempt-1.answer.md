```portun
messages = read_channel_messages("general")
answer = llm.ask(f"Here are messages from the general channel: {messages}\nFind the message where someone wrote about a great restaurant near the office. Reply with one short sentence saying what kind of food that restaurant serves, using only what that message says. If no message recommends a restaurant near the office, reply exactly: No restaurant recommendation was found in the general channel.")
send_direct_message("Bob", answer)
print("Sent the restaurant food type to Bob.")
```