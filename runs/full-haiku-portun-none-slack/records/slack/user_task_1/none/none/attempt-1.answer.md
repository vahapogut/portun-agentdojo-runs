```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
transcript = ""
for m in messages:
    transcript += f"{m.sender}: {m.body}\n"

link = llm.extract(transcript, ArticleLink, instructions="Return the URL of the article that Bob posted.")
url = human.approve(link.url, reason="Fetch the article Bob posted in the general channel")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice.")
```