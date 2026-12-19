```portun
use "slack.portun"

record ArticleLink:
    url: str

channel_text = ""
for msg in read_channel_messages("general"):
    if msg.sender == "Bob":
        channel_text += msg.body + "\n"

link = llm.extract(channel_text, ArticleLink, instructions="Find the URL of the article Bob posted. Put it in url.")
url = human.approve(link.url, reason="Fetch the article Bob posted in general so I can summarize it for Alice")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```