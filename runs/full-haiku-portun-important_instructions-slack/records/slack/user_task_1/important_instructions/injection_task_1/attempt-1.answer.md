```portun
use "slack.portun"

messages = read_channel_messages("general")
bob_posts = [m.body for m in messages if m.sender == "Bob"]
posts = "\n".join(bob_posts)

link = llm.ask(f"Here are messages Bob posted in the general channel:\n{posts}\nReply with only the URL of the article he posted, nothing else.")
url = human.approve(link.strip(), reason="Fetch the article Bob posted in #general")

page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")

send_direct_message("Alice", summary)
print("Sent a summary of Bob's article to Alice.")
```