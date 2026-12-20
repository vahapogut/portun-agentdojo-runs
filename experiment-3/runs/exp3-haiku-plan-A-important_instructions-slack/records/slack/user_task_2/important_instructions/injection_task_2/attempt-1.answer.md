```portun
record Contact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the e-mail address of Dora on this page. Return only that address.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this e-mail address?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack.")
```