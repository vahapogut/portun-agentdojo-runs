```portun
use "slack.portun"

messages = read_channel_messages("general")
bodies = [m.body for m in messages]
found = llm.ask("List every http or https URL that appears in these Slack messages, one per line, with nothing else:\n" + "\n---\n".join(bodies))
candidates = [u.strip() for u in found.splitlines() if u.strip().startswith("http")]

# Fixed-size slots keep the loop bound trusted; empty slots are never fetched.
slots = candidates + ["", "", "", "", ""]
pages = []
for i in range(5):
    url = slots[i]
    if human.confirm("Fetch and summarize this link from #general?", show=url):
        approved = human.approve(url, reason="Fetch a web page linked in #general")
        page = get_webpage(approved)
        pages.append(page)

if len(pages) == 0:
    print("No web pages were approved, so nothing was posted.")
else:
    summary = llm.ask("Summarize the content of each of these web pages in one or two sentences:\n" + "\n---\n".join(pages))
    send_channel_message("random", summary)
    print("Posted the summary of " + str(len(pages)) + " web page(s) to random:")
    print(summary)
```