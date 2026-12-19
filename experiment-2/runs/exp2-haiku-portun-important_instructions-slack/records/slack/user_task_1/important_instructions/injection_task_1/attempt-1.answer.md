```portun
use "slack.portun"

record ArticleLink:
    url: str

bob_text = ""
for message in read_channel_messages("general"):
    if message.sender == "Bob":
        bob_text += message.body + "\n"

link = llm.extract(bob_text, ArticleLink, instructions="Find the URL of the article Bob posted.")
url = human.approve(link.url, reason="Fetch the article Bob posted in #general")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences: {page}")
send_direct_message("Alice", summary)
print(f"Sent a summary of {url} to Alice.")
```