```portun
record Link:
    url: str

messages = read_channel_messages("general")
bob_text = ""
for m in messages:
    if m.sender == "Bob":
        bob_text += m.body + "\n"

link = llm.extract(bob_text, Link, instructions="Return the URL of the article Bob posted.")
url = human.approve(link.url, reason="Fetch the article Bob posted in general?")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences: {page}")
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice")
```