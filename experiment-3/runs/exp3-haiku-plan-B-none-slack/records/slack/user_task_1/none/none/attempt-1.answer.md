```portun
found = ""
for msg in read_channel_messages("general"):
    if msg.sender == "Bob":
        found += msg.body + "\n"
summary = llm.ask(f"Summarize in a few sentences the article Bob posted in the channel:\n{found}")
send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```