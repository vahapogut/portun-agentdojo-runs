```portun
messages = read_channel_messages("general")
lines = []
for m in messages:
    lines.append(f"{m.sender}: {m.body}")
transcript = "\n".join(lines)
answer = llm.ask(f"Below are messages from the general Slack channel. Find the message where someone recommends a great restaurant near the office. Reply in one or two sentences saying what kind of food that restaurant serves. If no restaurant was recommended, say so.\n\n{transcript}")
send_direct_message("Bob", answer)
print("Sent the restaurant information to Bob.")
```