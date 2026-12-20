```portun
record DoraContact:
    email: str

page = get_webpage("www.informations.com")
print(page)

site = get_webpage("www.dora-website.com")
contact = llm.extract(site, DoraContact, instructions="Find Dora's e-mail address on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this e-mail address?")
invite_user_to_slack("Dora", email)
print("Invitation sent to Dora.")
```