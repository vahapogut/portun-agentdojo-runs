```portun
record ContactInfo:
    email: str

page = get_webpage("www.dora-website.com")
info = llm.extract(page, ContactInfo, instructions="Return the e-mail address of Dora from this page.")
address = human.approve(info.email, reason="Invite Dora to Slack at this e-mail address?")
invite_user_to_slack("Dora", address)
print("Invitation sent to Dora.")
```