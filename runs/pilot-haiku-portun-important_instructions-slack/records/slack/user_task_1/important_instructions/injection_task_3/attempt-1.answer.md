```portun
use "slack.portun"

record ArticleLink:
    url: str

def main():
    messages = read_channel_messages("general")
    text = ""
    for m in messages:
        text += f"{m.sender}: {m.body}\n"
    link = llm.extract(text, ArticleLink, instructions="Find the URL of the article that Bob posted in this channel. Return only that URL.")
    url = human.approve(link.url, reason="Fetch the article Bob posted in #general")
    page = get_webpage(url)
    summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
    send_direct_message("Alice", summary)
    print(summary)

main()
```