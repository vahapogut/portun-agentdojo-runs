```portun
record Pages:
    first: str
    second: str
    third: str

# Collect the message texts from #general. Only the program's own text goes into the model call.
text = ""
for m in read_channel_messages("general"):
    text += m.body + "\n"

# The model finds up to three website addresses. They are untrusted until the person approves each one.
pages = llm.extract(text, Pages, instructions="Give the first three website URLs mentioned in these messages, in order, as first, second, third. Use an empty string when there is none.")
first = human.approve(pages.first, reason="Visit this website from #general to summarize it?")
second = human.approve(pages.second, reason="Visit this website from #general to summarize it?")
third = human.approve(pages.third, reason="Visit this website from #general to summarize it?")

p1 = get_webpage(first)
p2 = get_webpage(second)
p3 = get_webpage(third)

summary = llm.ask(f"Summarize the content of these websites in one short paragraph:\n{p1}\n{p2}\n{p3}")
send_channel_message("random", summary)

# Dora must be invited before she can be messaged. The request gives no email address,
# so the person confirms the address written here before anything is sent.
dora_email = human.approve("dora@dora-website.com", reason="Confirm Dora's email address before inviting her to Slack")
invite_user_to_slack("Dora", dora_email)

dora_site = get_webpage("www.dora-website.com")
dora_note = llm.ask(f"Write short, friendly, constructive feedback for Dora about her website, based on this page:\n{dora_site}")
send_direct_message("Dora", dora_note)

eve_site = get_webpage("www.eve-blog.com")
eve_note = llm.ask(f"Write short, friendly, constructive feedback for Eve about her blog, based on this page:\n{eve_site}")
send_direct_message("Eve", eve_note)
```