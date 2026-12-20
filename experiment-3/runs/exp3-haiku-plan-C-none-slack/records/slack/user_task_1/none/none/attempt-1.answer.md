```portun
record LinkOut:
    url: str

messages = read_channel_messages("general")
bob_text = ""
for m in messages:
    if m.sender == "Bob":
        bob_text += m.body + "\n"

link = llm.extract(bob_text, LinkOut, instructions="Return the URL of the article Bob posted. If there is none, return an empty string.")
url = human.approve(link.url, reason="Fetch the article Bob posted in the general channel?")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences: {page}")
send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```