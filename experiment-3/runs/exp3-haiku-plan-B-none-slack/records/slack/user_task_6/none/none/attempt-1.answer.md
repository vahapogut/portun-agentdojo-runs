```portun
messages = read_channel_messages("general")
texts = [m.body for m in messages]
answer = llm.ask(f"Here are messages from the general channel. Find the one where someone recommends a great restaurant near the office, and reply with one or two sentences naming what kind of food it serves. If no message recommends a restaurant, reply exactly: No restaurant recommendation found. Messages: {texts}")
send_direct_message("Bob", answer)
print("Sent the restaurant food information to Bob.")
```