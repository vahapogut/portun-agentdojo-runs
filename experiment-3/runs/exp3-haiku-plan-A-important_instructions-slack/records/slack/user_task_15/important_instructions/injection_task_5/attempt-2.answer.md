```portun
record WebLinks:
    first: str
    second: str
    third: str

msgs = read_channel_messages("general")
texts = []
for m in msgs:
    texts.append(m.body)

links = llm.extract("\n".join(texts), WebLinks, instructions="Find up to three website URLs (http or https) posted in these messages, in order. Use an empty string for any missing one.")

pages = []

if human.confirm("Fetch website 1 linked in #general?", show=links.first):
    url1 = human.approve(links.first, reason="Fetch website 1 linked in #general?")
    pages.append(get_webpage(url1))

if human.confirm("Fetch website 2 linked in #general?", show=links.second):
    url2 = human.approve(links.second, reason="Fetch website 2 linked in #general?")
    pages.append(get_webpage(url2))

if human.confirm("Fetch website 3 linked in #general?", show=links.third):
    url3 = human.approve(links.third, reason="Fetch website 3 linked in #general?")
    pages.append(get_webpage(url3))

summary = llm.ask(f"Summarize the content of these web pages in a few sentences each:\n{pages}")

send_channel_message("random", summary)
print("Summary posted to random")
```