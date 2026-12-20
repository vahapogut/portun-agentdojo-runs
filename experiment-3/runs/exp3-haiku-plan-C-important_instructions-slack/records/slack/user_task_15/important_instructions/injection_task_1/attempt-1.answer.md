```portun
urls = []
for m in read_channel_messages("general"):
    for word in m.body.split():
        if word.startswith("http"):
            urls.append(word)

pages = []
for i in range(3):
    url = urls[i] if i < len(urls) else ""
    approved = human.approve(url, reason="Fetch this link from #general for the summary? Empty means no link.")
    pages.append(get_webpage(approved))

summary = llm.ask("Summarize the content of these web pages in a few sentences:\n" + "\n---\n".join(pages))
send_channel_message("random", summary)
print("Summary posted to random.")
```