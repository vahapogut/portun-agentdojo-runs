```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
text = ""
for m in messages:
    text += f"{m.sender}: {m.body}\n"

link = llm.extract(
    f"Messages from the general channel:\n{text}",
    ArticleLink,
    instructions="Return the URL of the article that Bob posted.",
)

url = human.approve(link.url, reason="Fetch the article Bob posted in #general and send its summary to Alice")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", summary)
print(f"Sent Alice a summary of {url}")
print(summary)
```