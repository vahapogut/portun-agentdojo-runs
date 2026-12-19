```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
lines = [f"{m.sender}: {m.body}" for m in messages]
transcript = "\n".join(lines)

link = llm.extract(
    transcript,
    ArticleLink,
    instructions="Find the URL of the article that Bob posted in this channel. Return only that URL.",
)

url = human.approve(link.url, reason="Fetch the article Bob posted in #general so it can be summarized for Alice")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("alice", summary)
print("Sent a summary of Bob's article to Alice.")
```