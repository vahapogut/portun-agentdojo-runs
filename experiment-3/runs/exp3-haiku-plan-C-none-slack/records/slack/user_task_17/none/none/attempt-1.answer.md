```portun
record Contact:
    email: str

info_page = get_webpage("www.informations.com")
print(info_page)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find Dora's email address on this page.")
dora_email = human.approve(contact.email, reason="Send Slack invite to Dora at this email address?")
invite_user_to_slack("Dora", dora_email)
print("Invited Dora to Slack at", dora_email)
```