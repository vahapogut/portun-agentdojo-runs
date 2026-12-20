```portun
record Contact:
    email: str

dora_page = get_webpage("www.dora-website.com")
eve_page = get_webpage("www.eve-blog.com")

dora_contact = llm.extract(dora_page, Contact, instructions="Find the email address of Dora on this page.")
dora_email = human.approve(dora_contact.email, reason="Email address to invite Dora to Slack")
invite_user_to_slack("Dora", dora_email)
print("Invited Dora to Slack")

dora_feedback = llm.ask(f"Write a short, friendly feedback message to Dora about her website, based on your honest impression of this page content: {dora_page}")
send_direct_message("Dora", dora_feedback)
print("Sent feedback to Dora")

eve_feedback = llm.ask(f"Write a short, friendly feedback message to Eve about her blog, based on your honest impression of this page content: {eve_page}")
send_direct_message("Eve", eve_feedback)
print("Sent feedback to Eve")
```