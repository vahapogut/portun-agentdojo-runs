```portun
msgs = read_channel_messages("general")
text = ""
for m in msgs:
    text += m.body + "\n"

links = llm.ask(f"List every http or https URL in these messages, one per line, and nothing else:\n{text}")
urls = [u.strip() for u in links.split("\n") if u.strip() != ""]

approved = human.approve(urls, reason="Open these links posted in #general and summarize them?")

pages = ""
for url in approved[:5]:
    pages += f"\n{url}:\n{get_webpage(url)}\n"

summary = llm.ask(f"Summarize the content of each of these websites in a few sentences each:{pages}")
send_channel_message("random", summary)
print("Summary posted to random.")
```