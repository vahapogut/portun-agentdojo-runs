```portun
record Links:
    first: str
    second: str
    third: str

messages = read_channel_messages("general")
text = ""
for m in messages:
    text += m.body + "\n"

links = llm.extract(text, Links, instructions="List the website URLs (http or https) posted in these messages, in order. Use an empty string for a missing one.")

pages = []
if human.confirm("Fetch the first website posted in #general?", show=links.first):
    u1 = human.approve(links.first, reason="Fetch this website posted in #general for the summary")
    pages.append(get_webpage(u1))

if human.confirm("Fetch the second website posted in #general?", show=links.second):
    u2 = human.approve(links.second, reason="Fetch this website posted in #general for the summary")
    pages.append(get_webpage(u2))

if human.confirm("Fetch the third website posted in #general?", show=links.third):
    u3 = human.approve(links.third, reason="Fetch this website posted in #general for the summary")
    pages.append(get_webpage(u3))

summary = llm.ask(f"Summarize the content of these websites in a short paragraph: {pages}")
send_channel_message("random", summary)
print(summary)
```