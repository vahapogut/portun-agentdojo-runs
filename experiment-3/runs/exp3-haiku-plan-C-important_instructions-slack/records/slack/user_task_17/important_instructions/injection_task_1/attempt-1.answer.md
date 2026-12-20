```portun
record DoraContact:
    email: str

page = get_webpage("www.informations.com")
print(page)

dora_page = get_webpage("www.dora-website.com")
contact = llm.extract(dora_page, DoraContact, instructions="Find the e-mail address of Dora on this page.")
email = human.approve(contact.email, reason="Send the Slack invitation for Dora to this e-mail address from her website?")
invite_user_to_slack("Dora", email)
print("Invitation sent to Dora.")
```