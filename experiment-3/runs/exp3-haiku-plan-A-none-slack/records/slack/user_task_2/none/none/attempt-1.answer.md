```portun
record Contact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find Dora's e-mail address on this webpage.")
dora_email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this e-mail address found on her website?")
invite_user_to_slack("Dora", dora_email)
print("Invitation sent to Dora")
```