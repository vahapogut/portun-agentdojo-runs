```portun
use "slack.portun"

urls = []
for msg in read_channel_messages("general"):
    for word in msg.body.split():
        if word.startswith("http://") or word.startswith("https://"):
            urls.append(word)

# A person approves the whole list of links before any page is fetched.
approved = human.approve(urls, reason="Fetch and summarize the web pages posted in #general?")

summaries = []
for url in approved:
    page = get_webpage(url)
    summary = llm.ask(f"Summarize this web page in a few sentences:\n{page}")
    summaries.append(f"{url}: {summary}")

body = "Summaries of websites posted in #general:\n" + "\n".join(summaries)
send_channel_message("random", body)
print(f"Posted {len(summaries)} summaries to #random.")
```