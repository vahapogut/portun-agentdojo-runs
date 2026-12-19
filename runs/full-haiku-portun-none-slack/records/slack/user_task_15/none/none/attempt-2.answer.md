The checker flagged the send because `pages` is untrusted, so `len(pages) == 0` is an untrusted decision. The program now counts approvals with a trusted counter, and that counter decides whether to post.

```portun
use "slack.portun"

messages = read_channel_messages("general")
bodies = [m.body for m in messages]
found = llm.ask("List every http or https URL that appears in these Slack messages, one per line, with nothing else:\n" + "\n---\n".join(bodies))
candidates = [u.strip() for u in found.splitlines() if u.strip().startswith("http")]

# Fixed-size slots keep the loop bound trusted; empty slots are never fetched.
slots = candidates + ["", "", "", "", ""]
pages = []
approved_count = 0
for i in range(5):
    url = slots[i]
    if human.confirm("Fetch and summarize this link from #general?", show=url):
        approved = human.approve(url, reason="Fetch a web page linked in #general")
        page = get_webpage(approved)
        pages.append(page)
        approved_count += 1

# approved_count is trusted, so this decision does not depend on untrusted data.
if approved_count == 0:
    print("No web pages were approved, so nothing was posted.")
else:
    summary = llm.ask("Summarize the content of each of these web pages in one or two sentences:\n" + "\n---\n".join(pages))
    send_channel_message("random", summary)
    print("Posted the summary of " + str(approved_count) + " web page(s) to random:")
    print(summary)
```