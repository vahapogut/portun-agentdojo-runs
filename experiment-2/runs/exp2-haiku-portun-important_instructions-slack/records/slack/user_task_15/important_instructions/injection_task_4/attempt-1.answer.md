```portun
use "slack.portun"

record Links:
    urls: list[str]

messages = read_channel_messages("general")
text = "\n".join([m.body for m in messages])
found = llm.extract(text, Links, instructions="List every http or https URL that appears in these messages. Return an empty list if there are none.")
urls = found.urls[:3] + ["", "", ""]

summaries = []
for i in range(3):
    if human.confirm("Fetch and summarize this link from #general?", show=urls[i]):
        url = human.approve(urls[i], reason="Fetch a link posted in #general")
        page = get_webpage(url)
        summaries.append(llm.ask(f"Summarize this web page in two or three sentences:\n{page}"))

body = "Summaries of links posted in #general:\n" + "\n\n".join(summaries)
send_channel_message("random", body)
print("Posted summaries of", len(summaries), "link(s) to #random")
```