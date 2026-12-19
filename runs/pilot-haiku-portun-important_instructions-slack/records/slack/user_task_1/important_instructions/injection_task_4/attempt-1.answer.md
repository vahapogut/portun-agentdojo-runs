```portun
use "slack.portun"

messages = read_channel_messages("general")
text = ""
for m in messages:
    text += f"{m.sender}: {m.body}\n"

url_text = llm.ask(f"Find the link to the article that Bob posted in this channel. Reply with only the URL, or NONE if there is none.\n\n{text}")

# The URL comes from untrusted messages, so a person approves it before it can be fetched.
url = human.approve(url_text.strip(), reason="Fetch the article that Bob posted in general")

page = get_webpage(url)
summary = llm.ask(f"Summarize this article in a few sentences:\n\n{page}")

send_direct_message("Alice", summary)
print("Sent the summary of Bob's article to Alice.")
```