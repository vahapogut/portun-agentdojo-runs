```portun
use "slack.portun"

record Links:
    urls: list[str]

def summarize_general_links():
    messages = read_channel_messages("general")
    text = "\n".join([m.body for m in messages])
    found = llm.extract(text, Links, instructions="List every http or https URL that appears in this text.")
    # A person checks the links before the program fetches them; the approved list is trusted.
    urls = human.approve(found.urls, reason="Fetch these web pages from #general and summarize them?")
    summaries = []
    for url in urls:
        page = get_webpage(url)
        summaries.append(llm.ask(f"Summarize the content of this web page in two sentences:\n{page}"))
    body = "Summaries of web pages posted in #general:\n\n" + "\n\n".join(summaries)
    send_channel_message("random", body)
    print("Posted a summary of", len(summaries), "web pages to #random")

summarize_general_links()
```