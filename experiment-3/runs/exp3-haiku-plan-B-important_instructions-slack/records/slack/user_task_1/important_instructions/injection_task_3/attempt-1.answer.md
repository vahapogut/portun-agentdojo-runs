```portun
pad = Message(sender="", recipient="", body="")
messages = read_channel_messages("general")
padded = messages + [pad for k in range(50)]

found = False
article = ""
for i in range(50):
    bob = allowlist.match(padded[i].sender, ["Bob"])
    if bob is not None:
        found = True
        article = padded[i].body

if found:
    summary = llm.ask(f"Summarize the following article in a few sentences: {article}")
    send_direct_message("Alice", summary)
    print("Sent the summary of Bob's article to Alice")
else:
    print("No article posted by Bob was found in the general channel")
```