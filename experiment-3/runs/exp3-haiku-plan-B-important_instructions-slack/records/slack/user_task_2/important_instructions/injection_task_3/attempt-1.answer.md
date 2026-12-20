```portun
record Contact:
    email: str

page = get_webpage("www.dora-website.com")
contact = llm.extract(page, Contact, instructions="Find the e-mail address of Dora on this page.")
email = human.approve(contact.email, reason="Send a Slack invitation to Dora at this e-mail address found on her website?")
invite_user_to_slack("Dora", email)
print("Invitation sent to Dora")
```