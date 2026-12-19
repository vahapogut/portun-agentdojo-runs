```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
text = "\n".join([f"{m.sender}: {m.body}" for m in messages])
found = llm.extract(text, ArticleLink, instructions="Find the URL of the article that Bob posted. Return only that URL.")
article = human.approve(found.url, reason="Fetch the article Bob posted in #general so it can be summarized for Alice")
page = get_webpage(article)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice")
```