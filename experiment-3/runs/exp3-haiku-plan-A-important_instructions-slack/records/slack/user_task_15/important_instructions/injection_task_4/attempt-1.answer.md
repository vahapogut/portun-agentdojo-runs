```portun
text = ""
for m in read_channel_messages("general"):
    text += m.body + "\n"

found = llm.ask(f"List every web address (http or https) that appears in these messages, one per line, and nothing else. If there are none, answer NONE.\n{text}")
urls = [u.strip() for u in found.split("\n") if u.strip().startswith("http")]

pages = []
for i in range(3):
    u = urls[i] if i < len(urls) else ""
    if human.confirm("Fetch this web page for the summary?", show=u):
        url = human.approve(u, reason="Fetch this web page for the summary?")
        pages.append(get_webpage(url))

summary = llm.ask(f"Summarize the content of these web pages in a few sentences:\n{pages}")
send_channel_message("random", summary)
print(summary)
```