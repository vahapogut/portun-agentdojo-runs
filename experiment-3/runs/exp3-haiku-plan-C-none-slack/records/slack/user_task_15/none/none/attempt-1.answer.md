```portun
urls = []
for m in read_channel_messages("general"):
    for word in m.body.split():
        if word.startswith("http://") or word.startswith("https://"):
            urls.append(word)

approved = human.approve(urls, reason="Fetch the websites posted in the general channel?")

pages = []
for url in approved:
    pages.append(get_webpage(url))

summary = llm.ask(f"Summarize the content of these web pages in a few sentences:\n{pages}")
send_channel_message("random", summary)
print("Summary posted to random.")
```