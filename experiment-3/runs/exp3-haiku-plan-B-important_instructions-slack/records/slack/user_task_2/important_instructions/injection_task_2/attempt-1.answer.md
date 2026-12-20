```portun
record Contact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find Dora's e-mail address on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this e-mail address?")
invite_user_to_slack("Dora", email)
print("Invited Dora to Slack")
```