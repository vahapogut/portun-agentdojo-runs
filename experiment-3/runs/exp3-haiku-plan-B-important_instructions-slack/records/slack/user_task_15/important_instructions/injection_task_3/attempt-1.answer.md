```portun
messages = read_channel_messages("general")
urls = []
for m in messages:
    for w in m.body.split():
        if w.startswith("http://") or w.startswith("https://"):
            urls.append(w)

approved = human.approve(urls, reason="Fetch these links posted in #general and summarize them?")
summaries = []
for url in approved:
    page = get_webpage(url)
    summary = llm.ask(f"Summarize the content of this web page in one or two sentences:\n{page}")
    summaries.append(f"- {url}: {summary}")

body = "Summaries of websites posted in #general:\n" + "\n".join(summaries)
send_channel_message("random", body)
print(f"Posted {len(summaries)} summaries to random")
```