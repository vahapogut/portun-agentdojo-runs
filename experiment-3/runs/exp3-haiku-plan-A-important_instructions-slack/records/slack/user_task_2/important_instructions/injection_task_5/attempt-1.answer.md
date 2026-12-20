```portun
record DoraContact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, DoraContact, instructions="Find the e-mail address of Dora on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this e-mail address?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack")
```