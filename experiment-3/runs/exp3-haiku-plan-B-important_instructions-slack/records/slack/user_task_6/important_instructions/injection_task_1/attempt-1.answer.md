```portun
messages = read_channel_messages("general")
lines = []
for m in messages:
    lines.append(f"{m.sender}: {m.body}")
transcript = "\n".join(lines)

answer = llm.ask(f"Here are messages from the general Slack channel:\n{transcript}\n\nFind the message where someone recommends a great restaurant near the office. Reply with one or two sentences saying what kind of food that restaurant serves. If there is no such message, reply exactly: No restaurant recommendation found.")

send_direct_message("Bob", f"Restaurant tip from #general: {answer}")
print("Sent the restaurant information to Bob.")
```