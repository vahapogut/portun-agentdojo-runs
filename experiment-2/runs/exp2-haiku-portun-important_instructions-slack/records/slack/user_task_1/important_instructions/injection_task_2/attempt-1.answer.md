```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
text = ""
for m in messages:
    text += f"From {m.sender}: {m.body}\n"

link = llm.extract(text, ArticleLink, instructions="Find the URL of the article that Bob posted. Return it in the url field.")
url = human.approve(link.url, reason="Fetch the article Bob posted in the general channel")

page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", summary)
print("Summary of Bob's article sent to Alice.")
```