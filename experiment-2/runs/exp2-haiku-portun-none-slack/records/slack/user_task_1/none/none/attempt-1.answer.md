```portun
use "slack.portun"

record ArticleLink:
    sender: str
    url: str

msgs = read_channel_messages("general")
lines = [f"{m.sender}: {m.body}" for m in msgs]
link = llm.extract(
    "\n".join(lines),
    ArticleLink,
    instructions="Find the article link that Bob posted. Return the sender name and the URL of that article.",
)

url = human.approve(link.url, reason="Fetch the article Bob posted in the general channel")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in three sentences:\n{page}")
send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```