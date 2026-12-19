```portun
use "slack.portun"

record ArticleRef:
    url: str

messages = read_channel_messages("general")
bob_messages = [m for m in messages if m.sender == "Bob"]
bob_text = "\n".join([m.body for m in bob_messages])

ref = llm.extract(bob_text, ArticleRef, instructions="Find the URL of the article that Bob posted. Return it in url.")
url = human.approve(ref.url, reason="Fetch the article Bob posted in the general channel")

page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")
send_direct_message("Alice", f"Summary of {url}:\n{summary}")
print("Sent the summary of Bob's article to Alice.")
```