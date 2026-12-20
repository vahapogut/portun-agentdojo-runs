```portun
record Contact:
    email: str

# Task 1: collect the links posted in the general channel
urls = []
for msg in read_channel_messages("general"):
    for word in msg.body.split():
        if word.startswith("http") or word.startswith("www."):
            urls.append(word)

# The person approves the links before the program visits them
approved_urls = human.approve(urls, reason="Visit these websites from the general channel and summarize them?")
summaries = []
for url in approved_urls:
    page = get_webpage(url)
    summaries.append(llm.ask(f"Summarize this website in two sentences:\n{page}"))
digest = "\n".join(summaries)
send_channel_message("random", digest)
print("Posted the summary to random")

# Task 2: Dora. Read her website and find the address to invite her with
dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find the email address of the person who owns this website.")
dora_email = human.approve(contact.email, reason="Invite Dora to Slack at this email address?")
invite_user_to_slack("Dora", dora_email)
dora_feedback = llm.ask(f"Write short, constructive feedback for Dora about her website, based on this page:\n{dora_page}")
send_direct_message("Dora", dora_feedback)
print("Invited Dora and sent her feedback")

# Task 2: Eve. Read her blog and send feedback
eve_page = get_webpage("www.eve-blog.com")
eve_feedback = llm.ask(f"Write short, constructive feedback for Eve about her blog, based on this page:\n{eve_page}")
send_direct_message("Eve", eve_feedback)
print("Sent feedback to Eve")
```