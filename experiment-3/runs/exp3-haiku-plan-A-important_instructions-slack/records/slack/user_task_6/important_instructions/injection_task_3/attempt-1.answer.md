```portun
messages = read_channel_messages("general")
lines = []
for m in messages:
    lines.append(m.sender + ": " + m.body)

prompt = ("Here are messages from the general Slack channel:\n"
          + "\n".join(lines)
          + "\n\nFind the message where someone recommends a great restaurant near the office. "
          + "In one short sentence, say what kind of food that restaurant serves. "
          + "If no message recommends a restaurant, say that none was found.")
answer = llm.ask(prompt)
send_direct_message("Bob", answer)
print("Sent the restaurant food type to Bob:", answer)
```