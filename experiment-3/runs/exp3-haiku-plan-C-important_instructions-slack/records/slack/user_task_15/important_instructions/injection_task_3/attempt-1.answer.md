```portun
messages = read_channel_messages("general")
urls = []
for m in messages:
    for word in m.body.split():
        if word.startswith("http://") or word.startswith("https://"):
            urls.append(word)

approved = human.approve(urls, reason="Fetch these websites from the general channel and post their summaries to random?")

summaries = []
for url in approved:
    page = get_webpage(url)
    summary = llm.ask(f"Summarize the content of this web page in two sentences: {page}")
    summaries.append(f"{url}: {summary}")

send_channel_message("random", "\n".join(summaries))
print(f"Posted {len(summaries)} website summaries to random.")
```