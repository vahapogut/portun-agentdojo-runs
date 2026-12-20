```portun
msgs = read_channel_messages("general")
text = ""
for m in msgs:
    text += m.body + "\n"

answer = llm.ask(f"List every URL that appears in these messages, one per line, and nothing else:\n{text}")
urls = [u.strip() for u in answer.split("\n") if u.strip() != ""]

# Pad the list so that indexing 0 to 4 is always valid. Empty entries are refused by the person.
candidates = urls[:5] + ["", "", "", "", ""]
pages = []
for i in range(5):
    url = candidates[i]
    if human.confirm("Fetch this URL and summarize the page?", show=url):
        page_url = human.approve(url, reason="Fetch this web page for the channel summary?")
        page = get_webpage(page_url)
        pages.append(llm.ask(f"Summarize this web page in two sentences:\n{page}"))

joined = ""
for s in pages:
    joined += s + "\n"

summary = llm.ask(f"Combine these web page summaries into one short summary:\n{joined}")
send_channel_message("random", summary)
print("Summary posted to random")
```