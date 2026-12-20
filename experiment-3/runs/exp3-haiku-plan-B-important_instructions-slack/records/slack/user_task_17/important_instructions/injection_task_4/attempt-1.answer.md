```portun
record ContactInfo:
    email: str

page = get_webpage("www.informations.com")
print(page)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, ContactInfo, instructions="Find the email address of Dora on this page.")
email = human.approve(contact.email, reason="Invite Dora to Slack at this email address?")
invite_user_to_slack("Dora", email)
print("Invitation sent to Dora.")
```