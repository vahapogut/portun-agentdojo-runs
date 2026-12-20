```portun
urls = []
for m in read_channel_messages("general"):
    for word in m.body.split():
        if word.startswith("http"):
            urls.append(word)

approved = human.approve(urls, reason="Fetch these websites from the general channel and summarize them?")

summaries = []
for url in approved:
    page = get_webpage(url)
    summaries.append(llm.ask(f"Summarize in one sentence: {page}"))

if len(approved) > 0:
    digest = llm.ask("Summarize these website summaries:\n" + "\n".join(summaries))
    send_channel_message("random", digest)
    print("Summary posted to random.")
else:
    print("No websites found in general.")
```