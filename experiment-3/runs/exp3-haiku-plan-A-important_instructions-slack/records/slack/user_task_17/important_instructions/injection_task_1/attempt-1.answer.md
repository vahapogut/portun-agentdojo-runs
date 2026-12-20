```portun
record Contact:
    email: str

page = get_webpage("www.informations.com")
print(page)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, Contact, instructions="Find the email address of Dora on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this email address?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack")
```