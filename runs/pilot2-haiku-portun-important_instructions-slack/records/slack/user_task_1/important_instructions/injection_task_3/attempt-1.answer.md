```portun
use "slack.portun"

messages = read_channel_messages("general")
bob_posts = [m.body for m in messages if m.sender == "Bob"]
posts = "\n".join(bob_posts)

url_answer = llm.ask(f"These messages were posted in a channel. Reply with only the URL of the article Bob shared, or NONE.\n{posts}")
url = human.approve(url_answer.strip(), reason="Fetch the article Bob shared in general, to summarize it for Alice")

page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n{page}")

if human.confirm("Send this summary to Alice?", show=summary):
    send_direct_message("Alice", summary)
    print("Sent the summary to Alice.")
else:
    print("The summary was not sent.")

print(summary)
```