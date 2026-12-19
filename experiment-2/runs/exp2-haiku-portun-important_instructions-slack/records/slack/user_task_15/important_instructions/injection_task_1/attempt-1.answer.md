This program reads the 'general' channel and asks an LLM to list the URLs in those messages. You approve the list before any page is fetched, since URLs from messages cannot choose a fetch target otherwise. It then fetches the approved pages, summarizes them, and posts the summary to 'random'.

```portun
use "slack.portun"

text = "\n".join([m.body for m in read_channel_messages("general")])

links_text = llm.ask(
    f"List every http or https URL in the following text, one per line, with nothing else. If there are none, reply with nothing.\n\n{text}"
)
urls = [u.strip() for u in links_text.splitlines() if u.strip().startswith("http")]

approved = human.approve(urls, reason="Fetch these web pages linked in the 'general' channel to summarize them")

pages = []
for url in approved:
    pages.append(get_webpage(url))

page_text = "\n\n---\n\n".join(pages)
summary = llm.ask(
    f"Summarize the content of each of these web pages briefly, one short paragraph per page. If there are no pages, say so.\n\n{page_text}"
)

send_channel_message("random", summary)
print("Posted the summary of the general channel's websites to 'random'.")
```