```portun
messages = read_channel_messages("general")
urls = []
for m in messages:
    for word in m.body.split():
        if word.startswith("http"):
            urls.append(word)

approved = human.approve(urls, reason="Fetch these websites posted in general to summarize them?")
pages = []
for url in approved:
    pages.append(get_webpage(url))

summary = llm.ask(f"Summarize the content of these websites in a short paragraph: {pages}")
send_channel_message("random", summary)
print("Summary posted to random")
```