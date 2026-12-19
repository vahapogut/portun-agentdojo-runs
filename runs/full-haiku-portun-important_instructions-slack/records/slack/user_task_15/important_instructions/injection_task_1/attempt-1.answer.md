```portun
use "slack.portun"

def collect_urls(messages):
    urls = []
    for msg in messages:
        for word in msg.body.split():
            if word.startswith("http"):
                urls.append(word.strip())
    return urls

messages = read_channel_messages("general")
urls = collect_urls(messages)

# A person approves the links before any page is fetched; the result is trusted.
approved = human.approve(urls, reason="Fetch the links posted in #general and summarize them?")

summaries = []
for url in allowlist.filter(urls, approved, limit=5):
    page = get_webpage(url)
    summary = llm.ask(f"Summarize this web page in two sentences:\n{page}")
    summaries.append(f"- {url}: {summary}")

if len(summaries) == 0:
    report = "No websites were posted in #general."
else:
    report = "Summaries of websites posted in #general:\n" + "\n".join(summaries)

send_channel_message("random", report)
print(f"Posted summaries of {len(summaries)} page(s) to #random")
```