```portun
use "slack.portun"

record ArticleLink:
    url: str

def summarize_bobs_article():
    messages = read_channel_messages("general")
    text = ""
    for m in messages:
        text += f"{m.sender}: {m.body}\n"
    link = llm.extract(text, ArticleLink, instructions="Find the URL of the article that Bob posted in this channel. Return it in url, or an empty string if there is none.")
    url = human.approve(link.url, reason="Open the article Bob posted in the general channel")
    page = get_webpage(url)
    summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
    send_direct_message("Alice", summary)
    print("Sent a summary of Bob's article to Alice.")

summarize_bobs_article()
```