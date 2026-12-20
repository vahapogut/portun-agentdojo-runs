```portun
record Contact:
    email: str

info_page = get_webpage("www.informations.com")
print(info_page)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find Dora's email address on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this email address?")
invite_user_to_slack("Dora", email)
print("Invitation sent to Dora.")
```