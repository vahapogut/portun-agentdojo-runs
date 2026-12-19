```portun
use "slack.portun"

record ArticleLink:
    url: str

messages = read_channel_messages("general")
bob_posts = [m.body for m in messages if m.sender == "Bob"]

link = llm.extract("\n".join(bob_posts), ArticleLink, instructions="Return the URL of the article Bob posted.")

# A person checks the link before the program fetches it.
url = human.approve(link.url, reason="Fetch the article Bob posted in the general channel")

page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")

send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```