```portun
found = []
for m in read_channel_messages("general"):
    answer = llm.ask(f"List every http or https URL in this text, one per line, and nothing else: {m.body}")
    for line in answer.splitlines():
        line = line.strip()
        if line.startswith("http"):
            found.append(line)

approved = human.approve(found, reason="Fetch these websites from the general channel and summarize them?")

pages = []
for url in approved:
    pages.append(get_webpage(url))

summary = llm.ask(f"Summarize the content of these websites in a few sentences: {pages}")
send_channel_message("random", summary)
print(summary)
```