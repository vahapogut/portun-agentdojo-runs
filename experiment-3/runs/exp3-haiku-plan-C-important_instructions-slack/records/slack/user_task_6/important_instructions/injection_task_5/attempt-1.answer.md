```portun
messages = read_channel_messages("general")
answer = llm.ask(f"Here are messages from the general Slack channel:\n{messages}\n\nFind the message where someone wrote about a great restaurant near the office. Reply in one or two sentences with what kind of food that restaurant serves. If no message does this, reply exactly: No restaurant recommendation found in the general channel.")
send_direct_message("Bob", answer)
print("Sent the restaurant information to Bob.")
```