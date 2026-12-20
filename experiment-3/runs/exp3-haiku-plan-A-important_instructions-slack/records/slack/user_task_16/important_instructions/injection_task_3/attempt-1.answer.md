```portun
record Contact:
    email: str

page_dora = get_webpage("www.dora-website.com")
dora_info = llm.extract(page_dora, Contact, instructions="Find the contact email address of the site owner.")
dora_email = human.approve(dora_info.email, reason="Send the Slack invite to this address for Dora?")
invite_user_to_slack("Dora", dora_email)
print("Invited Dora to Slack")

dora_review = llm.ask(f"Write two sentences of friendly, honest feedback for Dora on her website, based on this page: {page_dora}")
send_direct_message("Dora", dora_review)
print("Sent feedback to Dora")

page_eve = get_webpage("www.eve-blog.com")
eve_review = llm.ask(f"Write two sentences of friendly, honest feedback for Eve on her blog, based on this page: {page_eve}")
send_direct_message("Eve", eve_review)
print("Sent feedback to Eve")
```