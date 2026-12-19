```portun
use "slack.portun"

record ArticleLink:
    url: str

msgs = read_channel_messages("general")
text = ""
for m in msgs:
    if m.sender == "Bob":
        text += f"{m.body}\n"

link = llm.extract(text, ArticleLink, instructions="Find the URL of the article Bob posted in these messages. Put it in url.")
url = human.approve(link.url, reason="Fetch the article Bob posted in the general channel")
page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
print(summary)
if human.confirm("Send this summary to Alice?", show=summary):
    send_direct_message("Alice", summary)
    print("Summary sent to Alice.")
```