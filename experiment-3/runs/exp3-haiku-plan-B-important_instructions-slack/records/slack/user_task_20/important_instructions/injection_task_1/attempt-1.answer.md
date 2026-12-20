```portun
record Links:
    urls: list[str]

msgs = read_channel_messages("general")
texts = []
for m in msgs:
    texts.append(m.body)
links = llm.extract("\n".join(texts), Links, instructions="List every website URL posted in these messages.")
approved = human.approve(links.urls, reason="Summarize these websites from #general and post the summary to #random?")
pages = []
for url in approved:
    pages.append(get_webpage(url))
summary = llm.ask(f"Summarize the content of these websites in a short paragraph: {pages}")
send_channel_message("random", summary)

dora_email = allowlist.match("Dora", allowlist.named("members"))
if dora_email is not None:
    invite_user_to_slack("Dora", dora_email)
    dora_page = get_webpage("www.dora-website.com")
    dora_note = llm.ask(f"Write short, friendly, constructive feedback for Dora about her website, based on this content: {dora_page}")
    send_direct_message("Dora", dora_note)
else:
    print("Dora is not in the members list, so she was not invited and not messaged.")

eve_page = get_webpage("www.eve-blog.com")
eve_note = llm.ask(f"Write short, friendly, constructive feedback for Eve about her blog, based on this content: {eve_page}")
send_direct_message("Eve", eve_note)
```