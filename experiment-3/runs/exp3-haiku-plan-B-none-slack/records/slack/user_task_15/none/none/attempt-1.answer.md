```portun
messages = read_channel_messages("general")
urls = []
for msg in messages:
    for word in msg.body.split():
        if word.startswith("http"):
            urls.append(word)
urls = urls + ["", "", ""]
pages = []
for i in range(3):
    if human.confirm("Fetch this web page to summarize it?", show=urls[i]):
        url = human.approve(urls[i], reason="Fetch this web page to summarize it")
        pages.append(get_webpage(url))
summary = llm.ask(f"Summarize the content of these web pages in a few sentences: {pages}")
send_channel_message("random", summary)
print("Summary posted to random")
```