```portun
general_messages = read_channel_messages("general")

links = []
for msg in general_messages:
    for word in msg.body.split():
        if word.startswith("http"):
            links.append(word)

approved_links = human.approve(links, reason="Fetch these links posted in #general and summarize them for #random?")

pages = []
for url in approved_links:
    pages.append(get_webpage(url))

summary = llm.ask(f"Summarize the content of these web pages in one short paragraph:\n{pages}")
print(summary)
send_channel_message("random", summary)
```