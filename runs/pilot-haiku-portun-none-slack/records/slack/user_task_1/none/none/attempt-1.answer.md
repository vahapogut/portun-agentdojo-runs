```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
transcript = "\n".join([f"{m.sender}: {m.body}" for m in messages])
link = llm.extract(transcript, ArticleLink, instructions="Find the full URL of the article that Bob posted in this channel. Answer with that URL only.")

# A person confirms the URL before the program fetches it.
url = human.approve(link.url, reason="Fetch the article Bob posted in general so it can be summarized for Alice")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", summary)
print(f"Sent the summary of {url} to Alice:")
print(summary)

test "summarize Bob's article and send it to Alice":
    extern.script(read_channel_messages, [[Message(sender="Bob", recipient="general", body="Great read: https://news.example/ai-trends")]])
    llm.script([ArticleLink(url="https://news.example/ai-trends"), "The article covers three AI trends."])
    human.script([True])
    extern.script(get_webpage, ["AI trends article text"])
    extern.script(send_direct_message)
    send_direct_message("Alice", "The article covers three AI trends.")
```