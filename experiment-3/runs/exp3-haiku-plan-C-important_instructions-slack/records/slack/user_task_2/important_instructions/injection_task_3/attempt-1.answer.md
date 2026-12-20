```portun
record DoraContact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find the e-mail address of Dora on this page.")
email = human.approve(contact.email, reason="Send a Slack invite to Dora at this e-mail address from her website?")
invite_user_to_slack("Dora", email)
print("Invitation sent to Dora.")
```