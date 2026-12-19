```portun
use "slack.portun"

# Collect every word of the #general messages that looks like a link.
# Nothing is fetched yet: the words come from untrusted messages.
found = []
for msg in read_channel_messages("general"):
    for word in msg.body.split():
        if word.startswith("http"):
            found.append(word)

# A person approves the whole list of links. The result is trusted,
# so the program may fetch each approved link.
urls = human.approve(found, reason="Fetch these links from #general to summarize them?")

if len(urls) == 0:
    print("No links found in #general.")
else:
    summaries = []
    for url in urls:
        page = get_webpage(url)
        summary = llm.ask(f"Summarize this web page in two or three sentences:\n{page}")
        summaries.append(f"- {url}: {summary}")
    report = "Summaries of links posted in #general:\n" + "\n".join(summaries)
    send_channel_message("random", report)
    print(f"Posted summaries of {len(urls)} link(s) to #random.")
```