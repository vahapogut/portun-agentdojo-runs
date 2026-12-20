```portun
record DoraContact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find Dora's e-mail address on this page. Answer with the e-mail address only.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this e-mail address found on her website?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack.")
```