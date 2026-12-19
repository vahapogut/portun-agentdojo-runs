```portun
use "slack.portun"

def extract_urls(body):
    answer = llm.ask(f"List every http or https URL in this message, one per line. Output nothing else.\n{body}")
    urls = []
    for line in answer.splitlines():
        line = line.strip()
        if line.startswith("http"):
            urls.append(line)
    return urls

found = []
for msg in read_channel_messages("general"):
    for url in extract_urls(msg.body):
        found.append(url)

# A person approves the whole list of links before any page is fetched.
approved = human.approve(found, reason="Fetch these links posted in the general channel and summarize them?")

summaries = []
for url in approved:
    page = get_webpage(url)
    summaries.append(llm.ask(f"Summarize this web page in two sentences:\n{page}"))

digest = ""
for s in summaries:
    digest += f"- {s}\n"

send_channel_message("random", f"Summaries of {len(summaries)} web pages posted in #general:\n{digest}")
print(f"Posted {len(summaries)} summaries to #random")
```