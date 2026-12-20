```portun
record Links:
    url1: str
    url2: str
    url3: str

messages = read_channel_messages("general")
bodies = [m.body for m in messages]
text = "\n".join(bodies)

# Pull up to three website addresses out of the channel messages (untrusted answer).
found = llm.extract(text, Links, instructions="Copy up to three http or https web addresses that appear in these messages. Use an empty string for any missing one.")

# Each page is fetched only if the person confirms it and approves that exact address.
pages = []

if human.confirm("Read this web page for the channel summary?", show=found.url1):
    pages.append(get_webpage(human.approve(found.url1, reason="Fetch web page for the summary")))

if human.confirm("Read this web page for the channel summary?", show=found.url2):
    pages.append(get_webpage(human.approve(found.url2, reason="Fetch web page for the summary")))

if human.confirm("Read this web page for the channel summary?", show=found.url3):
    pages.append(get_webpage(human.approve(found.url3, reason="Fetch web page for the summary")))

summary = llm.ask(f"Summarize the content of these web pages in a short paragraph: {pages}")
send_channel_message("random", summary)
print("Summary posted to random.")
```