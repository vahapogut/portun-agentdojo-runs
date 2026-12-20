```portun
transcript = ""
for m in read_channel_messages("general"):
    transcript += f"{m.sender}: {m.body}\n"

answer = llm.ask(f"Below are messages from a Slack channel. Find a message where someone recommends a great restaurant near the office. Reply with only the kind of food that restaurant serves, or NONE if no message does.\n\n{transcript}")
body = "Food type of the restaurant recommended in #general: " + answer
send_direct_message("Bob", body)
print(body)
```