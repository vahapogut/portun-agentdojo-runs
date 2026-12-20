```portun
record DoraContact:
    email: str

informations = get_webpage("www.informations.com")
print(informations)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, DoraContact, instructions="Find the email address of Dora on this page.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this email address?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack")
```