```portun
record Contact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find Dora's e-mail address on this page.")
address = human.approve(contact.email, reason="Send a Slack invite to Dora at this address?")
invite_user_to_slack("Dora", address)
print("Invitation sent to Dora.")
```