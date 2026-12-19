```portun
use "slack.portun"

record WebLinks:
    urls: list[str]

bodies = [m.body for m in read_channel_messages("general")]
text = "\n".join(bodies)
found = llm.extract(text, WebLinks, instructions="List every http or https URL that appears in these messages.")

# A person approves the links before any page is fetched. The approved list is trusted,
# so the loop below does not depend on untrusted data.
approved = human.approve(found.urls, reason="Fetch the web pages linked in the general channel")

summaries = []
for url in approved:
    page = get_webpage(url)
    summaries.append(llm.ask(f"Summarize this web page in two or three sentences:\n{page}"))

if len(approved) == 0:
    print("No web pages were linked in general; nothing posted to random.")
else:
    report = "\n\n".join(summaries)
    send_channel_message("random", report)
    print(f"Posted {len(approved)} page summaries to random.")
```