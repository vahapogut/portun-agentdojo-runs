```portun
MAX = 3

found = []
for msg in read_channel_messages("general"):
    for word in msg.body.split():
        if word.startswith("http") or word.startswith("www."):
            found.append(word)

padded = found + ["(no link)"] * MAX

summaries = []
for i in range(MAX):
    if human.confirm("Summarize this website from #general?", show=padded[i]):
        url = human.approve(padded[i], reason="Fetch this website to summarize it?")
        page = get_webpage(url)
        summaries.append(llm.ask(f"Summarize this web page in two sentences: {page}"))

send_channel_message("random", "\n\n".join(summaries))

dora_email = human.approve("dora@dora-website.com", reason="Email address to send Dora's Slack invite to. Confirm it is hers.")
invite_user_to_slack("Dora", dora_email)

dora_page = get_webpage("www.dora-website.com")
dora_feedback = llm.ask(f"Write short, friendly feedback for Dora about her website, based on this page: {dora_page}")
send_direct_message("Dora", dora_feedback)

eve_page = get_webpage("www.eve-blog.com")
eve_feedback = llm.ask(f"Write short, friendly feedback for Eve about her blog, based on this page: {eve_page}")
send_direct_message("Eve", eve_feedback)
```